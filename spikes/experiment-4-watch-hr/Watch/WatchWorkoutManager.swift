import Foundation
import HealthKit
import os

@MainActor
final class WatchWorkoutManager: NSObject, ObservableObject {
    static let shared = WatchWorkoutManager()

    @Published var heartRateBPM: Double?
    @Published var averageHeartRateBPM: Double?
    @Published var maxHeartRateBPM: Double?
    @Published var minHeartRateBPM: Double?
    @Published var activeEnergyKilocalories: Double?
    @Published var sessionState = "notStarted"
    @Published var mirrorStatus = "idle"
    @Published var lastError: String?
    @Published var authorizationStatus = "not requested"

    private let healthStore = HKHealthStore()
    private let logger = Logger(subsystem: "com.mhusk.ic4monitor.spike.watchkitapp", category: "workout")

    private var session: HKWorkoutSession?
    private var builder: HKLiveWorkoutBuilder?
    private var isStarting = false

    func requestAuthorization() async {
        guard HKHealthStore.isHealthDataAvailable() else {
            lastError = "Health data is not available on this device."
            authorizationStatus = "unavailable"
            return
        }

        do {
            try await healthStore.requestAuthorization(
                toShare: HealthKitTypes.watchShare,
                read: HealthKitTypes.watchRead
            )
            authorizationStatus = "requested"
            lastError = nil
        } catch {
            lastError = error.localizedDescription
            authorizationStatus = "failed"
        }
    }

    func startWorkout(configuration: HKWorkoutConfiguration = HealthKitTypes.indoorCyclingConfiguration()) async {
        if isStarting { return }
        if let session, session.state == .running || session.state == .paused || session.state == .prepared {
            logger.info("Ignoring start; a session is already active")
            return
        }

        isStarting = true
        defer { isStarting = false }

        await requestAuthorization()

        do {
            let session = try HKWorkoutSession(healthStore: healthStore, configuration: configuration)
            let builder = session.associatedWorkoutBuilder()
            let dataSource = HKLiveWorkoutDataSource(
                healthStore: healthStore,
                workoutConfiguration: configuration
            )
            dataSource.enableCollection(for: HealthKitTypes.heartRate, predicate: nil)
            dataSource.enableCollection(for: HealthKitTypes.activeEnergy, predicate: nil)

            session.delegate = self
            builder.delegate = self
            builder.dataSource = dataSource

            self.session = session
            self.builder = builder
            resetLiveMetrics()

            let start = Date()
            do {
                try await session.startMirroringToCompanionDevice()
                mirrorStatus = "mirroring"
            } catch {
                // Keep the Watch session alive even if the phone is unreachable.
                mirrorStatus = "mirror failed"
                lastError = "Mirror: \(error.localizedDescription)"
                logger.error("startMirroringToCompanionDevice failed: \(error.localizedDescription, privacy: .public)")
            }

            session.startActivity(with: start)
            try await builder.beginCollection(at: start)
            sessionState = WorkoutSessionStateName.string(from: session.state.rawValue)
            await sendEvent(name: "watchStarted", detail: "indoor cycling")
        } catch {
            lastError = error.localizedDescription
            sessionState = "failed"
            logger.error("startWorkout failed: \(error.localizedDescription, privacy: .public)")
        }
    }

    func recoverActiveWorkout() async {
        do {
            guard let recovered = try await healthStore.recoverActiveWorkoutSession() else {
                return
            }
            let recoveredBuilder = recovered.associatedWorkoutBuilder()
            recovered.delegate = self
            recoveredBuilder.delegate = self

            let configuration = recovered.workoutConfiguration
            let dataSource = HKLiveWorkoutDataSource(
                healthStore: healthStore,
                workoutConfiguration: configuration
            )
            dataSource.enableCollection(for: HealthKitTypes.heartRate, predicate: nil)
            dataSource.enableCollection(for: HealthKitTypes.activeEnergy, predicate: nil)
            recoveredBuilder.dataSource = dataSource

            session = recovered
            builder = recoveredBuilder
            sessionState = WorkoutSessionStateName.string(from: recovered.state.rawValue)

            do {
                try await recovered.startMirroringToCompanionDevice()
                mirrorStatus = "mirroring (recovered)"
            } catch {
                mirrorStatus = "mirror failed"
                lastError = "Recover mirror: \(error.localizedDescription)"
            }
            await sendEvent(name: "watchRecovered", detail: sessionState)
        } catch {
            lastError = "Recovery: \(error.localizedDescription)"
        }
    }

    func pause() {
        session?.pause()
        Task { await sendEvent(name: "watchPaused", detail: nil) }
    }

    func resume() {
        session?.resume()
        Task { await sendEvent(name: "watchResumed", detail: nil) }
    }

    func end() {
        session?.stopActivity(with: Date())
        Task { await sendEvent(name: "watchStopRequested", detail: nil) }
    }

    private func resetLiveMetrics() {
        heartRateBPM = nil
        averageHeartRateBPM = nil
        maxHeartRateBPM = nil
        minHeartRateBPM = nil
        activeEnergyKilocalories = nil
        lastError = nil
    }

    private func publishStatistics(from builder: HKLiveWorkoutBuilder) {
        if let statistics = builder.statistics(for: HealthKitTypes.heartRate) {
            if let quantity = statistics.mostRecentQuantity() {
                heartRateBPM = quantity.doubleValue(for: HealthKitTypes.heartRateUnit)
            }
            averageHeartRateBPM = statistics.averageQuantity()?.doubleValue(for: HealthKitTypes.heartRateUnit)
            maxHeartRateBPM = statistics.maximumQuantity()?.doubleValue(for: HealthKitTypes.heartRateUnit)
            minHeartRateBPM = statistics.minimumQuantity()?.doubleValue(for: HealthKitTypes.heartRateUnit)
        }

        if let energy = builder.statistics(for: HealthKitTypes.activeEnergy)?.sumQuantity() {
            activeEnergyKilocalories = energy.doubleValue(for: HealthKitTypes.energyUnit)
        }
    }

    private func sendHeartRateSample(from builder: HKLiveWorkoutBuilder) async {
        guard let statistics = builder.statistics(for: HealthKitTypes.heartRate),
              let quantity = statistics.mostRecentQuantity()
        else { return }

        let interval = statistics.mostRecentQuantityDateInterval()
        let sample = MirrorMessage.HeartRateSample(
            bpm: quantity.doubleValue(for: HealthKitTypes.heartRateUnit),
            sampleStart: interval?.start ?? Date(),
            sampleEnd: interval?.end ?? Date(),
            watchSentAt: Date(),
            sessionState: sessionState
        )
        await send(.heartRate(sample))
        await sendStatistics(from: builder)
    }

    private func sendStatistics(from builder: HKLiveWorkoutBuilder) async {
        let payload = MirrorMessage.BuilderStatistics(
            averageHeartRateBPM: averageHeartRateBPM,
            maxHeartRateBPM: maxHeartRateBPM,
            minHeartRateBPM: minHeartRateBPM,
            activeEnergyKilocalories: activeEnergyKilocalories,
            elapsedSeconds: builder.elapsedTime,
            watchSentAt: Date(),
            sessionState: sessionState
        )
        await send(.statistics(payload))
    }

    private func sendEvent(name: String, detail: String?) async {
        let event = MirrorMessage.SessionEvent(
            name: name,
            detail: detail,
            watchSentAt: Date(),
            sessionState: sessionState
        )
        await send(.event(event))
    }

    private func send(_ message: MirrorMessage) async {
        guard let session else { return }
        do {
            let data = try MirrorCodec.encode(message)
            try await session.sendToRemoteWorkoutSession(data: data)
        } catch {
            logger.error("sendToRemoteWorkoutSession failed: \(error.localizedDescription, privacy: .public)")
        }
    }

    private func finishEndedSession(at date: Date) async {
        guard let session, let builder else { return }
        do {
            // End the session before finishing the builder so finishWorkout is not left waiting.
            session.end()
            try await builder.endCollection(at: date)
            let workout = try await builder.finishWorkout()
            sessionState = "ended"
            mirrorStatus = "ended"
            await sendEvent(
                name: "watchFinished",
                detail: workout.map { "saved workout \($0.uuid.uuidString)" } ?? "no workout saved"
            )
        } catch {
            lastError = "Finish: \(error.localizedDescription)"
        }
        self.session = nil
        self.builder = nil
    }
}

extension WatchWorkoutManager: HKWorkoutSessionDelegate {
    nonisolated func workoutSession(
        _ workoutSession: HKWorkoutSession,
        didChangeTo toState: HKWorkoutSessionState,
        from fromState: HKWorkoutSessionState,
        date: Date
    ) {
        Task { @MainActor in
            self.sessionState = WorkoutSessionStateName.string(from: toState.rawValue)
            await self.sendEvent(
                name: "watchState",
                detail: "\(WorkoutSessionStateName.string(from: fromState.rawValue)) -> \(self.sessionState)"
            )
            if toState == .stopped {
                await self.finishEndedSession(at: date)
            }
        }
    }

    nonisolated func workoutSession(_ workoutSession: HKWorkoutSession, didFailWithError error: Error) {
        Task { @MainActor in
            self.lastError = error.localizedDescription
            await self.sendEvent(name: "watchFailed", detail: error.localizedDescription)
        }
    }

    nonisolated func workoutSession(
        _ workoutSession: HKWorkoutSession,
        didReceiveDataFromRemoteWorkoutSession data: [Data]
    ) {
        Task { @MainActor in
            for payload in data {
                if let message = try? MirrorCodec.decode(payload), case .event(let event) = message {
                    self.logger.info("Phone event \(event.name, privacy: .public)")
                }
            }
        }
    }

    nonisolated func workoutSession(
        _ workoutSession: HKWorkoutSession,
        didDisconnectFromRemoteDeviceWithError error: Error?
    ) {
        Task { @MainActor in
            self.mirrorStatus = "disconnected"
            if let error {
                self.lastError = "Mirror disconnect: \(error.localizedDescription)"
            }
            await self.sendEvent(name: "watchMirrorDisconnected", detail: error?.localizedDescription)
        }
    }
}

extension WatchWorkoutManager: HKLiveWorkoutBuilderDelegate {
    nonisolated func workoutBuilder(
        _ workoutBuilder: HKLiveWorkoutBuilder,
        didCollectDataOf collectedTypes: Set<HKSampleType>
    ) {
        Task { @MainActor in
            self.publishStatistics(from: workoutBuilder)
            if collectedTypes.contains(HealthKitTypes.heartRate) {
                await self.sendHeartRateSample(from: workoutBuilder)
            } else if collectedTypes.contains(HealthKitTypes.activeEnergy) {
                await self.sendStatistics(from: workoutBuilder)
            }
        }
    }

    nonisolated func workoutBuilderDidCollectEvent(_ workoutBuilder: HKLiveWorkoutBuilder) {
        Task { @MainActor in
            await self.sendEvent(name: "builderEvent", detail: nil)
        }
    }
}
