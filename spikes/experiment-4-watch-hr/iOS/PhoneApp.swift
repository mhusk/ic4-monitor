import SwiftUI
import UIKit

@main
struct IC4MonitorSpikeApp: App {
    @UIApplicationDelegateAdaptor(PhoneAppDelegate.self) private var appDelegate
    @StateObject private var controller = PhoneSessionController.shared
    @Environment(\.scenePhase) private var scenePhase

    var body: some Scene {
        WindowGroup {
            PhoneContentView()
                .environmentObject(controller)
        }
        .onChange(of: scenePhase) { _, phase in
            controller.recordScenePhase(phase)
        }
    }
}

final class PhoneAppDelegate: NSObject, UIApplicationDelegate {
    func application(
        _ application: UIApplication,
        didFinishLaunchingWithOptions launchOptions: [UIApplication.LaunchOptionsKey: Any]? = nil
    ) -> Bool {
        // Assign the mirroring handler before any UI appears so a background
        // launch from the Watch still receives the session.
        PhoneSessionController.shared.prepare()
        return true
    }
}
