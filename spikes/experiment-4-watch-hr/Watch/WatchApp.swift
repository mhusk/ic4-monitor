import HealthKit
import SwiftUI
import WatchKit

@main
struct IC4MonitorSpikeWatchApp: App {
    @WKApplicationDelegateAdaptor(WatchAppDelegate.self) private var appDelegate
    @StateObject private var workoutManager = WatchWorkoutManager.shared

    var body: some Scene {
        WindowGroup {
            WatchWorkoutView()
                .environmentObject(workoutManager)
        }
    }
}

final class WatchAppDelegate: NSObject, WKApplicationDelegate {
    func applicationDidFinishLaunching() {
        Task { @MainActor in
            await WatchWorkoutManager.shared.requestAuthorization()
        }
    }

    /// iPhone called `HKHealthStore.startWatchApp(toHandle:)`.
    func handle(_ workoutConfiguration: HKWorkoutConfiguration) {
        Task { @MainActor in
            await WatchWorkoutManager.shared.startWorkout(configuration: workoutConfiguration)
        }
    }

    /// watchOS relaunched the app because a workout session is still active.
    func handleActiveWorkoutRecovery() {
        Task { @MainActor in
            await WatchWorkoutManager.shared.recoverActiveWorkout()
        }
    }
}
