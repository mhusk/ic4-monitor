# ic4-monitor
An iOS + Apple Watch monitor for the Schwinn IC4 indoor bike. Reads power and cadence over Bluetooth FTMS, merges Watch heart rate, shows glanceable zones and intervals to replace the bike computer, and saves every ride — power, cadence, HR — to Apple Health.

## Experiments

| Experiment | Notes |
|---|---|
| 1. IC4 BLE / FTMS dump | [docs/experiment-1-ftms-dump.md](docs/experiment-1-ftms-dump.md) |
| 4. Watch HR mirrored to iPhone | [docs/experiment-4-watch-hr.md](docs/experiment-4-watch-hr.md) — throwaway spike in `spikes/experiment-4-watch-hr/`; device ride still required |

## Experiment 4 spike (Watch HR)

Open `spikes/experiment-4-watch-hr/IC4MonitorSpike.xcodeproj` on a Mac with Xcode 15+, set a Development Team on both targets, and run the iPhone scheme on a **physical** iPhone paired with Apple Watch (iOS 17+ / watchOS 10+). Follow the ride protocol in `docs/experiment-4-watch-hr.md`. After the ride, summarize the phone JSONL with:

```bash
python3 scripts/summarize-hr-log.py path/to/hr-log-….jsonl
```

Linux can only run the structure check:

```bash
python3 scripts/check-experiment-4-spike.py
```
