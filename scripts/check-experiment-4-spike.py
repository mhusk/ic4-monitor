#!/usr/bin/env python3
"""Linux-side structure check for the Experiment 4 spike. Does not compile Swift."""

from __future__ import annotations

import plistlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPIKE = ROOT / "spikes" / "experiment-4-watch-hr"

REQUIRED_FILES = [
    SPIKE / "IC4MonitorSpike.xcodeproj" / "project.pbxproj",
    SPIKE / "Shared" / "MirrorMessage.swift",
    SPIKE / "Shared" / "HealthKitTypes.swift",
    SPIKE / "Watch" / "WatchApp.swift",
    SPIKE / "Watch" / "WatchWorkoutManager.swift",
    SPIKE / "Watch" / "WatchWorkoutView.swift",
    SPIKE / "Watch" / "Info.plist",
    SPIKE / "Watch" / "IC4MonitorSpikeWatch.entitlements",
    SPIKE / "iOS" / "PhoneApp.swift",
    SPIKE / "iOS" / "PhoneSessionController.swift",
    SPIKE / "iOS" / "PhoneContentView.swift",
    SPIKE / "iOS" / "HRSampleLog.swift",
    SPIKE / "iOS" / "Info.plist",
    SPIKE / "iOS" / "IC4MonitorSpike.entitlements",
    ROOT / "docs" / "experiment-4-watch-hr.md",
    ROOT / "docs" / "experiment-4-ride-notes-template.md",
]

SOURCE_NEEDLES = {
    SPIKE / "Watch" / "WatchWorkoutManager.swift": [
        "HKWorkoutSession",
        "HKLiveWorkoutBuilder",
        "HKLiveWorkoutDataSource",
        "enableCollection(for: HealthKitTypes.heartRate",
        "enableCollection(for: HealthKitTypes.activeEnergy",
        "startMirroringToCompanionDevice",
        "associatedWorkoutBuilder",
        "beginCollection",
    ],
    SPIKE / "Watch" / "WatchApp.swift": [
        "handle(_ workoutConfiguration: HKWorkoutConfiguration)",
        "handleActiveWorkoutRecovery",
    ],
    SPIKE / "iOS" / "PhoneSessionController.swift": [
        "workoutSessionMirroringStartHandler",
        "startWatchApp(toHandle:",
        "didReceiveDataFromRemoteWorkoutSession",
        "heartRateBPM",
    ],
    SPIKE / "iOS" / "HRSampleLog.swift": [
        "jsonl",
        "heartRateBPM",
        "sampleStart",
        "sampleEnd",
    ],
    SPIKE / "Shared" / "HealthKitTypes.swift": [
        "activityType = .cycling",
        "locationType = .indoor",
    ],
}


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    for path in REQUIRED_FILES:
        if not path.is_file():
            fail(f"missing {path.relative_to(ROOT)}")

    watch_plist = plistlib.loads((SPIKE / "Watch" / "Info.plist").read_bytes())
    phone_plist = plistlib.loads((SPIKE / "iOS" / "Info.plist").read_bytes())
    watch_entitlements = plistlib.loads(
        (SPIKE / "Watch" / "IC4MonitorSpikeWatch.entitlements").read_bytes()
    )
    phone_entitlements = plistlib.loads(
        (SPIKE / "iOS" / "IC4MonitorSpike.entitlements").read_bytes()
    )

    if watch_plist.get("WKApplication") is not True:
        fail("Watch Info.plist must set WKApplication")
    if watch_plist.get("WKCompanionAppBundleIdentifier") != "com.mhusk.ic4monitor.spike":
        fail("Watch companion bundle ID mismatch")
    if "workout-processing" not in watch_plist.get("WKBackgroundModes", []):
        fail("Watch missing workout-processing background mode")
    if "workout-processing" not in phone_plist.get("UIBackgroundModes", []):
        fail("iPhone missing workout-processing background mode")
    if not watch_plist.get("NSHealthShareUsageDescription"):
        fail("Watch missing NSHealthShareUsageDescription")
    if not watch_plist.get("NSHealthUpdateUsageDescription"):
        fail("Watch missing NSHealthUpdateUsageDescription")
    if not phone_plist.get("NSHealthShareUsageDescription"):
        fail("iPhone missing NSHealthShareUsageDescription")
    if watch_entitlements.get("com.apple.developer.healthkit") is not True:
        fail("Watch missing HealthKit entitlement")
    if phone_entitlements.get("com.apple.developer.healthkit") is not True:
        fail("iPhone missing HealthKit entitlement")

    pbx = (SPIKE / "IC4MonitorSpike.xcodeproj" / "project.pbxproj").read_text()
    for needle in [
        "IC4MonitorSpike Watch App",
        "com.mhusk.ic4monitor.spike",
        "com.mhusk.ic4monitor.spike.watchkitapp",
        "Embed Watch Content",
        "WatchWorkoutManager.swift",
        "PhoneSessionController.swift",
        "IPHONEOS_DEPLOYMENT_TARGET = 17.0",
        "WATCHOS_DEPLOYMENT_TARGET = 10.0",
    ]:
        if needle not in pbx:
            fail(f"project.pbxproj missing {needle}")

    for path, needles in SOURCE_NEEDLES.items():
        text = path.read_text()
        for needle in needles:
            if needle not in text:
                fail(f"{path.relative_to(ROOT)} missing {needle}")

    print("Experiment 4 spike structure check passed.")
    print("watchOS/iOS compile was not attempted; this environment has no Xcode.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
