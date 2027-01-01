import Foundation
import HealthKit
import SwiftUI
import os

@MainActor
final class PhoneSessionController: NSObject, ObservableObject {
    static let shared = PhoneSessionController()

    @Published var heartRateBPM: Double?
    @Published var averageHeartRateBPM: Double?
    @Published var maxHeartRateBPM: Double?
    @Published var minHeartRateBPM: Double?
    @Published var activeEnergyKilocalories: Double?
    @Published var elapsedSeconds: TimeInterval?
    @Published var sessionState = "idle"
    @Published var mirrorStatus = "waiting for Watch"
    @Published var lastError: String?
    @Published var authorizationStatus = "not requested"
    @Published var sampleCount = 0
    @Published var lastSampleAt: Date?
    @Published var lastReceiveLatencyMs: Double?
    @Published var logFileURL: URL?
    @Published var recentSamples: [LoggedSample] = []

    struct LoggedSample: Identifiable {
        let id = UUID()
        let bpm: Double
        let sampleEnd: Date
        let receivedAt: Date
        let receiveLatencyMs: Double?
    }

    private let healthStore = HKHealthStore()
    private let logger = Logger(subsystem: "com.mhusk.ic4monitor.spike", category: "phone")
    private let log = HRSampleLog()
    private var session: HKWorkoutSession?
    private var prepared = false

    func prepare() {
        guard !prepared else { return }
        prepared = true

        healthStore.workoutSessionMirroringStartHandler = { [weak self] mirroredSession in
            Task { @MainActor in
                self?.attachMirroredSession(mirroredSession)
            }
        }
    }

    func requestAuthorization() async {
        prepare()
        guard HKHealthStore.isHealthDataAvailable() else {
            lastError = "Health data is not available on this device."
            authorizationStatus = "unavailable"
            return
        }

        do {
            try await healthStore.requestAuthorization(toShare: [], read: HealthKitTypes.phoneRead)
            authorizationStatus = "requested"
            lastError = nil
        } catch {
            lastError = error.localizedDescription
            authorizationStatus = "failed"
        }
    }

    func startFromPhone() async {
        await requestAuthorization()
        do {
            try beginLogIfNeeded()
            let configuration = HealthKitTypes.indoorCyclingConfiguration()
            try await healthStore.startWatchApp(toHandle: configuration)
            mirrorStatus = "launched Watch app"
            try? log.append(LogRecord(kind: "phoneLaunchedWatch", receivedAt: Date(), detail: "indoor cycling"))
        } catch {
            lastError = error.localizedDescription
            try? log.append(
                LogRecord(kind: "error", receivedAt: Date(), detail: error.localizedDescription)
            )
        }
    }

    func pause() {
        session?.pause()
        try? log.append(LogRecord(kind: "phonePaused", receivedAt: Date(), sessionState: sessionState))
    }

    func resume() {
        session?.resume()
        try? log.append(LogRecord(kind: "phoneResumed", receivedAt: Date(), sessionState: sessionState))
    }

    func end() {
        // Ending from the phone stops the mirrored session; the Watch finishes the builder.
        session?.stopActivity(with: Date())
        try? log.append(LogRecord(kind: "phoneStopRequested", receivedAt: Date(), sessionState: sessionState))
    }

    func recordScenePhase(_ phase: ScenePhase) {
        let name: String
        switch phase {
        case .active: name = "active"
        case .inactive: name = "inactive"
        case .background: name = "background"
        @unknown default: name = "unknown"
        }
        try? log.append(
            LogRecord(
                kind: "phoneScenePhase",
                receivedAt: Date(),
                sessionState: sessionState,
                eventName: name
            )
        )
    }

    private func attachMirroredSession(_ mirroredSession: HKWorkoutSession) {
        session = mirroredSession
        mirroredSession.delegate = self
        sessionState = WorkoutSessionStateName.string(from: mirroredSession.state.rawValue)
        mirrorStatus = "mirrored"
        do {
            try beginLogIfNeeded()
            try log.append(
                LogRecord(
                    kind: "mirrorAttached",
                    receivedAt: Date(),
                    sessionState: sessionState,
                    detail: "new HKWorkoutSession instance"
                )
            )
        } catch {
            lastError = error.localizedDescription
        }
    }

    private func beginLogIfNeeded() throws {
        if log.fileURL == nil {
            logFileURL = try log.startNewRide()
            sampleCount = 0
            recentSamples = []
        } else {
            logFileURL = log.fileURL
        }
    }

    private func handleRemoteData(_ payloads: [Data]) {
        let receivedAt = Date()
        for (index, payload) in payloads.enumerated() {
            do {
                let message = try MirrorCodec.decode(payload)
                try apply(message, receivedAt: receivedAt, batchIndex: index, batchCount: payloads.count)
            } catch {
                lastError = "Decode: \(error.localizedDescription)"
                try? log.append(
                    LogRecord(
                        kind: "decodeError",
                        receivedAt: receivedAt,
                        detail: error.localizedDescription,
                        batchIndex: index,
                        batchCount: payloads.count
                    )
                )
            }
        }
    }

    private func apply(
        _ message: MirrorMessage,
        receivedAt: Date,
        batchIndex: Int,
        batchCount: Int
    ) throws {
        try beginLogIfNeeded()

        switch message {
        case .heartRate(let sample):
            let receiveLatencyMs = receivedAt.timeIntervalSince(sample.watchSentAt) * 1000
            let sampleAgeMs = receivedAt.timeIntervalSince(sample.sampleEnd) * 1000
            heartRateBPM = sample.bpm
            lastSampleAt = sample.sampleEnd
            lastReceiveLatencyMs = receiveLatencyMs
            sampleCount += 1
            sessionState = sample.sessionState
            recentSamples.insert(
                LoggedSample(
                    bpm: sample.bpm,
                    sampleEnd: sample.sampleEnd,
                    receivedAt: receivedAt,
                    receiveLatencyMs: receiveLatencyMs
                ),
                at: 0
            )
            if recentSamples.count > 12 {
                recentSamples.removeLast()
            }
            try log.append(
                LogRecord(
                    kind: "heartRate",
                    receivedAt: receivedAt,
                    sampleStart: sample.sampleStart,
                    sampleEnd: sample.sampleEnd,
                    heartRateBPM: sample.bpm,
                    watchSentAt: sample.watchSentAt,
                    receiveLatencyMs: receiveLatencyMs,
                    sampleAgeMs: sampleAgeMs,
                    sessionState: sample.sessionState,
                    batchIndex: batchIndex,
                    batchCount: batchCount
                )
            )
        case .statistics(let statistics):
            averageHeartRateBPM = statistics.averageHeartRateBPM
            maxHeartRateBPM = statistics.maxHeartRateBPM
            minHeartRateBPM = statistics.minHeartRateBPM
            activeEnergyKilocalories = statistics.activeEnergyKilocalories
            elapsedSeconds = statistics.elapsedSeconds
            sessionState = statistics.sessionState
            try log.append(
                LogRecord(
                    kind: "statistics",
                    receivedAt: receivedAt,
                    watchSentAt: statistics.watchSentAt,
                    receiveLatencyMs: receivedAt.timeIntervalSince(statistics.watchSentAt) * 1000,
                    averageHeartRateBPM: statistics.averageHeartRateBPM,
                    maxHeartRateBPM: statistics.maxHeartRateBPM,
                    minHeartRateBPM: statistics.minHeartRateBPM,
                    activeEnergyKilocalories: statistics.activeEnergyKilocalories,
                    elapsedSeconds: statistics.elapsedSeconds,
                    sessionState: statistics.sessionState,
                    batchIndex: batchIndex,
                    batchCount: batchCount
                )
            )
        case .event(let event):
            sessionState = event.sessionState
            try log.append(
                LogRecord(
                    kind: "watchEvent",
                    receivedAt: receivedAt,
                    watchSentAt: event.watchSentAt,
                    receiveLatencyMs: receivedAt.timeIntervalSince(event.watchSentAt) * 1000,
                    sessionState: event.sessionState,
                    eventName: event.name,
                    detail: event.detail,
                    batchIndex: batchIndex,
                    batchCount: batchCount
                )
            )
        }
    }
}

extension PhoneSessionController: HKWorkoutSessionDelegate {
    nonisolated func workoutSession(
        _ workoutSession: HKWorkoutSession,
        didChangeTo toState: HKWorkoutSessionState,
        from fromState: HKWorkoutSessionState,
        date: Date
    ) {
        Task { @MainActor in
            self.sessionState = WorkoutSessionStateName.string(from: toState.rawValue)
            try? self.log.append(
                LogRecord(
                    kind: "phoneSessionState",
                    receivedAt: Date(),
                    sessionState: self.sessionState,
                    detail: "\(WorkoutSessionStateName.string(from: fromState.rawValue)) -> \(self.sessionState)"
                )
            )
            if toState == .ended {
                self.mirrorStatus = "ended"
            }
        }
    }

    nonisolated func workoutSession(_ workoutSession: HKWorkoutSession, didFailWithError error: Error) {
        Task { @MainActor in
            self.lastError = error.localizedDescription
            try? self.log.append(
                LogRecord(kind: "error", receivedAt: Date(), detail: error.localizedDescription)
            )
        }
    }

    nonisolated func workoutSession(
        _ workoutSession: HKWorkoutSession,
        didReceiveDataFromRemoteWorkoutSession data: [Data]
    ) {
        Task { @MainActor in
            self.handleRemoteData(data)
        }
    }

    nonisolated func workoutSession(
        _ workoutSession: HKWorkoutSession,
        didDisconnectFromRemoteDeviceWithError error: Error?
    ) {
        Task { @MainActor in
            self.mirrorStatus = "disconnected; Watch may reconnect"
            self.session = nil
            try? self.log.append(
                LogRecord(
                    kind: "mirrorDisconnected",
                    receivedAt: Date(),
                    sessionState: self.sessionState,
                    detail: error?.localizedDescription
                )
            )
        }
    }
}
