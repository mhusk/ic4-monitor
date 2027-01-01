import SwiftUI

struct PhoneContentView: View {
    @EnvironmentObject private var controller: PhoneSessionController

    var body: some View {
        NavigationStack {
            ScrollView {
                VStack(alignment: .leading, spacing: 16) {
                    heartRateHeader
                    statsRow
                    statusBlock
                    controls
                    logBlock
                    recentList
                }
                .padding()
            }
            .navigationTitle("Experiment 4")
            .task {
                await controller.requestAuthorization()
            }
        }
    }

    private var heartRateHeader: some View {
        VStack(alignment: .leading, spacing: 4) {
            Text(controller.heartRateBPM.map { String(format: "%.0f", $0) } ?? "--")
                .font(.system(size: 72, weight: .semibold, design: .rounded))
                .monospacedDigit()
            Text("bpm  ·  live Watch HR")
                .foregroundStyle(.secondary)
        }
    }

    private var statsRow: some View {
        HStack {
            stat("Avg", controller.averageHeartRateBPM, format: "%.0f")
            stat("Max", controller.maxHeartRateBPM, format: "%.0f")
            stat("Min", controller.minHeartRateBPM, format: "%.0f")
            stat("kcal", controller.activeEnergyKilocalories, format: "%.0f")
        }
    }

    private var statusBlock: some View {
        VStack(alignment: .leading, spacing: 4) {
            labeled("Session", controller.sessionState)
            labeled("Mirror", controller.mirrorStatus)
            labeled("HealthKit", controller.authorizationStatus)
            labeled("Samples", "\(controller.sampleCount)")
            if let latency = controller.lastReceiveLatencyMs {
                labeled("Last receive latency", String(format: "%.0f ms", latency))
            }
            if let elapsed = controller.elapsedSeconds {
                labeled("Elapsed", String(format: "%.0f s", elapsed))
            }
            if let error = controller.lastError {
                Text(error)
                    .foregroundStyle(.red)
                    .font(.footnote)
            }
        }
        .font(.subheadline)
    }

    private var controls: some View {
        VStack(spacing: 8) {
            Button("Start indoor ride on Watch") {
                Task { await controller.startFromPhone() }
            }
            .buttonStyle(.borderedProminent)

            HStack {
                Button("Pause") { controller.pause() }
                Button("Resume") { controller.resume() }
                Button("End", role: .destructive) { controller.end() }
            }
            .buttonStyle(.bordered)
        }
    }

    private var logBlock: some View {
        VStack(alignment: .leading, spacing: 8) {
            Text("Phone HR log")
                .font(.headline)
            if let url = controller.logFileURL {
                Text(url.lastPathComponent)
                    .font(.footnote.monospaced())
                ShareLink(item: url) {
                    Label("Share JSONL log", systemImage: "square.and.arrow.up")
                }
            } else {
                Text("A log file is created when the ride starts or the Watch mirrors a session.")
                    .font(.footnote)
                    .foregroundStyle(.secondary)
            }
        }
    }

    private var recentList: some View {
        VStack(alignment: .leading, spacing: 8) {
            Text("Recent samples")
                .font(.headline)
            if controller.recentSamples.isEmpty {
                Text("No HR samples yet.")
                    .foregroundStyle(.secondary)
            } else {
                ForEach(controller.recentSamples) { sample in
                    HStack {
                        Text(String(format: "%.0f bpm", sample.bpm))
                            .monospacedDigit()
                        Spacer()
                        Text(sample.sampleEnd.formatted(date: .omitted, time: .standard))
                            .foregroundStyle(.secondary)
                        if let latency = sample.receiveLatencyMs {
                            Text(String(format: "%.0f ms", latency))
                                .foregroundStyle(.secondary)
                                .monospacedDigit()
                        }
                    }
                    .font(.footnote)
                }
            }
        }
    }

    private func stat(_ label: String, _ value: Double?, format: String) -> some View {
        VStack {
            Text(value.map { String(format: format, $0) } ?? "--")
                .font(.title3.monospacedDigit())
            Text(label)
                .font(.caption)
                .foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity)
    }

    private func labeled(_ title: String, _ value: String) -> some View {
        HStack {
            Text(title)
                .foregroundStyle(.secondary)
            Spacer()
            Text(value)
        }
    }
}
