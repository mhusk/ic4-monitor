# Experiment 4: live Watch heart rate mirrored to iPhone

- **Date:** 2027-01-01
- **Issue:** https://github.com/mhusk/ic4-monitor/issues/4
- **Status:** Code spike landed. Device ride and field notes still required.
- **Spike app:** `spikes/experiment-4-watch-hr/IC4MonitorSpike.xcodeproj`
- **Requires:** physical iPhone (iOS 17+) paired with Apple Watch (watchOS 10+). Simulator mirroring is not a substitute.

Live Watch HR needs a watchOS `HKWorkoutSession`. An iPhone-only app cannot stream Watch HR. Since iOS 17 / watchOS 10 the Watch session can mirror to the companion iPhone (`startMirroringToCompanionDevice()`). This throwaway spike exists to measure cadence, latency, dropouts, backgrounding, pause, and whether builder statistics arrive for free.

This document is the ride protocol and notes template. Fill the **Record** tables after the 10-minute ride. Do not close issue #4 until those notes exist.

---

## 1. What the spike does

1. Watch requests HealthKit authorization, starts an indoor-cycling `HKWorkoutSession` + `HKLiveWorkoutBuilder`, and enables heart-rate and active-energy collection.
2. Watch calls `startMirroringToCompanionDevice()`. The iPhone app assigns `workoutSessionMirroringStartHandler` at launch so a background wake still receives the session.
3. Both screens show live HR. The Watch also shows avg/max HR and active energy from builder statistics.
4. The Watch forwards each HR sample (bpm + sample start/end + send time) and builder statistics to the phone with `sendToRemoteWorkoutSession`. The phone appends JSONL under `Documents/Experiment4Logs/`.
5. Start from the phone (`startWatchApp`) or from the Watch. Pause / resume / end from either device.

`HKLiveWorkoutBuilder` is watchOS-only on the iOS 17–25 SDKs this spike targets, so the phone display is fed by mirrored session data rather than a phone-side live builder.

---

## 2. Build and install (Mac + Xcode)

This Linux environment cannot compile watchOS/iOS targets. On a Mac:

1. Open `spikes/experiment-4-watch-hr/IC4MonitorSpike.xcodeproj`.
2. Select the **IC4MonitorSpike** target and the **IC4MonitorSpike Watch App** target. Set your Development Team on both.
3. Confirm bundle IDs:
   - iPhone: `com.mhusk.ic4monitor.spike`
   - Watch: `com.mhusk.ic4monitor.spike.watchkitapp`
   - Watch `WKCompanionAppBundleIdentifier` must stay equal to the iPhone bundle ID.
4. Enable the HealthKit capability if Xcode strips it; entitlements are already in the repo.
5. Run the iPhone scheme on the paired physical iPhone. That installs the Watch app too.
6. On first launch, grant Health access on **both** devices (HR, active energy, workouts).

Physical devices are required. Apple’s mirrored-workout sample also requires physical devices.

---

## 3. Ride protocol (10 minutes)

Hardware to note before starting: Watch model, watchOS, iPhone model, iOS, Watch fit (tight / typical / loose).

| Minute | Action |
|---|---|
| 0:00 | Start the indoor ride from the **phone**. Confirm both screens show HR within a few seconds. |
| 0:30–3:00 | Easy spinning. Note Watch-face HR vs spike Watch HR vs phone HR every ~30 s. |
| 3:00–5:00 | One hard interval. Note lag when HR climbs. |
| 5:00–6:00 | Easy. Drop the wrist / look away (Watch app background / wrist down). Note whether phone HR continues. |
| 6:00–7:00 | Grip the bars hard, then ride with a loose wrist. Note dropouts. |
| 7:00–8:00 | Lock the phone for ~60 s, then unlock. Share/inspect the JSONL: batched delivery vs gaps. |
| 8:00–8:30 | Pause from the Watch. Confirm both UIs show paused and HR collection behavior. |
| 8:30–9:00 | Resume from the **phone**. Confirm Watch resumes. |
| 9:00–10:00 | Easy spin. End from the Watch. Confirm the phone session ends and a workout appears in Health (Watch saved it). |

After the ride, AirDrop or share the JSONL from the phone screen, then:

```bash
python3 scripts/summarize-hr-log.py path/to/hr-log-….jsonl
```

---

## 4. Record (fill after the device ride)

### 4.1 Devices

| Field | Value |
|---|---|
| Date / local time | |
| Watch model / watchOS | |
| iPhone model / iOS | |
| Watch fit | |
| Started from | phone / Watch |

### 4.2 Cadence and latency

Compare three clocks: Watch face (or Workout app), spike Watch UI, phone UI.

| Observation | Value |
|---|---|
| Typical Watch builder HR interval (from JSONL `sampleEnd` deltas) | |
| Typical phone receive interval | |
| Phone receive latency (`watchSentAt` → phone `receivedAt`), median / p95 | |
| Sample age (`sampleEnd` → phone `receivedAt`), median / p95 | |
| Visible lag vs Watch face during the hard interval | |
| Phone UI update feel (instant / ~1 s / multi-second) | |

Paste the summarizer output here.

### 4.3 Dropouts

| Condition | HR held? | Gap length | Notes |
|---|---|---|---|
| Easy spin, Watch facing rider | | | |
| Wrist down / Watch app backgrounded | | | |
| Tight grip on bars | | | |
| Loose wrist | | | |
| Phone locked ~60 s | | | |

Apple documents that a suspended iPhone app receives mirrored payloads in batches, and HealthKit may wake the app only every few minutes. Record whether lock caused **display** freeze, **log** gaps, or both.

### 4.4 Session lifecycle

| Event | Watch UI | Phone UI | Log / Health |
|---|---|---|---|
| Start from phone | | | |
| Wrist down | | | |
| Phone lock | | | |
| Pause from Watch | | | |
| Resume from phone | | | |
| End from Watch | | | |
| Workout saved to Health? | | | |
| Start a second session while one is running | | | |
| Start Apple Workout / Fitness+ during our session | | | |

One Watch workout session at a time is a hard constraint for Experiment 6. If Fitness+ or the Workout app is started mid-spike, record the error (`errorAnotherWorkoutSessionStarted` or displacement).

### 4.5 Builder statistics

| Statistic | Appeared on Watch without extra code? | Forwarded to phone? | Notes |
|---|---|---|---|
| Average HR | | | |
| Max HR | | | |
| Min HR | | | |
| Active energy (kcal) | | | |
| Elapsed time | | | |

### 4.6 Disconnect / reconnect

| Event | What happened |
|---|---|
| Phone app force-quit mid-ride | |
| Watch and phone out of range, then back | |
| New mirrored `HKWorkoutSession` instance after reconnect? | |

---

## 5. Session lifecycle rules (known from APIs; confirm on device)

These are design constraints to confirm during the ride, not field results:

- Only the Watch owns the primary `HKWorkoutSession` and `HKLiveWorkoutBuilder`.
- The phone must set `workoutSessionMirroringStartHandler` at launch; the system may wake the phone app in the background and expects the handler promptly.
- Pause / resume / stop on either device is mirrored by HealthKit.
- End from the phone with `stopActivity`; the Watch should `end()` the session, then `endCollection` / `finishWorkout`. Do not `end()` the mirrored phone session.
- After `didDisconnectFromRemoteDeviceWithError`, the phone session object is invalid. If the Watch session is still running, watchOS retries mirroring and the phone handler is called again with a **new** session instance.
- A suspended iPhone app may receive `didReceiveDataFromRemoteWorkoutSession` with a batch of payloads, possibly minutes apart.
- watchOS allows one workout session at a time.

---

## 6. What still requires a real Watch and phone

The following cannot be done in this Linux environment:

- Compile or sign the iOS / watchOS targets (no Xcode, no Apple SDKs).
- Install on a paired Watch + iPhone.
- HealthKit authorization sheets.
- Live optical HR, cadence, latency vs the Watch face.
- Dropout behavior from wrist position or bar grip.
- Wrist-down backgrounding, phone lock, pause/resume.
- Whether builder statistics arrive for free on device.
- Workout save / Fitness app rendering (also Experiment 5).
- One-session-at-a-time displacement (Experiment 6).

Until those notes are filled in, issue #4 stays open.

---

## 7. JSONL log format

Each line is one JSON object. Important `kind` values:

| `kind` | Meaning |
|---|---|
| `rideStarted` | Phone opened a new log file |
| `heartRate` | One Watch HR sample forwarded to the phone |
| `statistics` | Builder avg/max/min HR, energy, elapsed |
| `watchEvent` | Watch lifecycle event (`watchStarted`, `watchPaused`, …) |
| `phoneScenePhase` | Phone `active` / `inactive` / `background` |
| `mirrorAttached` / `mirrorDisconnected` | Mirroring lifecycle |
| `phoneSessionState` | Mirrored session state changes |

HR lines include `sampleStart`, `sampleEnd`, `heartRateBPM`, `watchSentAt`, `receivedAt`, `receiveLatencyMs` (`receivedAt - watchSentAt`), and `sampleAgeMs` (`receivedAt - sampleEnd`).
