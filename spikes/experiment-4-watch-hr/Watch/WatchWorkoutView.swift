import SwiftUI

struct WatchWorkoutView: View {
    @EnvironmentObject private var workoutManager: WatchWorkoutManager

    var body: some View {
        ScrollView {
            VStack(spacing: 8) {
                Text(workoutManager.heartRateBPM.map { String(format: "%.0f", $0) } ?? "--")
                    .font(.system(size: 44, weight: .semibold, design: .rounded))
                    .monospacedDigit()
                Text("bpm")
                    .font(.caption2)
                    .foregroundStyle(.secondary)

                HStack {
                    metric("avg", workoutManager.averageHeartRateBPM, format: "%.0f")
                    metric("max", workoutManager.maxHeartRateBPM, format: "%.0f")
                    metric("kcal", workoutManager.activeEnergyKilocalories, format: "%.0f")
                }

                Text(workoutManager.sessionState)
                    .font(.caption)
                Text(workoutManager.mirrorStatus)
                    .font(.caption2)
                    .foregroundStyle(.secondary)
                    .multilineTextAlignment(.center)

                if let error = workoutManager.lastError {
                    Text(error)
                        .font(.caption2)
                        .foregroundStyle(.red)
                        .multilineTextAlignment(.center)
                }

                controls
            }
            .padding(.horizontal, 4)
        }
    }

    @ViewBuilder
    private var controls: some View {
        switch workoutManager.sessionState {
        case "running":
            Button("Pause") { workoutManager.pause() }
            Button("End", role: .destructive) { workoutManager.end() }
        case "paused":
            Button("Resume") { workoutManager.resume() }
            Button("End", role: .destructive) { workoutManager.end() }
        case "stopped", "ended":
            Text("Session ended")
                .font(.caption2)
            Button("Start indoor ride") {
                Task { await workoutManager.startWorkout() }
            }
        default:
            Button("Start indoor ride") {
                Task { await workoutManager.startWorkout() }
            }
        }
    }

    private func metric(_ label: String, _ value: Double?, format: String) -> some View {
        VStack(spacing: 2) {
            Text(value.map { String(format: format, $0) } ?? "--")
                .font(.caption)
                .monospacedDigit()
            Text(label)
                .font(.caption2)
                .foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity)
    }
}
