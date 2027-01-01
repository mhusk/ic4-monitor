# Experiment 1: Schwinn IC4 BLE / FTMS Data Dump

- **Date:** 2027-01-01
- **Issue:** https://github.com/mhusk/ic4-monitor/issues/1
- **Tool:** LightBlue (iOS) + console LCD comparison photo
- **Hardware / Firmware:** `IC Bike` (`Nautilus,Inc`), HW `IC Bike 2019`, FW `V1.2 21031801`

This firmware revision broadcasts far more than older IC4/C6 captures documented online (which only sent 9-byte `0x0244` packets). Every wishlist metric is broadcast directly over standard FTMS `0x2AD2` (`flags = 0x0374`, 19 bytes at ~1 Hz) — with one critical unit quirk on **Total Distance** (`0.001 mi` instead of meters when the console is in `MI` mode).

---

## 1. Summary & Wishlist Metric Mapping

| Metric | Availability | Source & Wire Format | Notes / Derived Extras |
|---|---|---|---|
| **Speed** | Broadcast directly | `0x2AD2` bytes 2–3 (`uint16` LE, `0.01 km/h`) | Spec-compliant metric speed; power-derived virtual flat-road speed. Convert to mph for US display. |
| **Cadence** | Broadcast directly | `0x2AD2` bytes 4–5 (`uint16` LE, `0.5 RPM`) | Finer than the console's segmented RPM bar. |
| **Distance** | Broadcast directly *(non-spec unit)* | `0x2AD2` bytes 6–8 (`uint24` LE) | **Quirk:** Sends **`0.001 miles` (milli-miles, `1.609344 m/unit`)** when console is in `MI` mode instead of spec meters. Accumulate positive deltas (handle `new < prev` sleep resets) and auto-detect `1.0` vs `1.609` scaling via integrated speed. |
| **Resistance** | Broadcast directly | `0x2AD2` bytes 9–10 (`sint16` LE, `0–100` integer) | Exact 1:1 match with console `Level`; updates live even at `0 RPM`. Ignores `0x2AD6`'s `1.0–26.0` range. |
| **Power (Watts)** | Broadcast directly | `0x2AD2` bytes 11–12 (`sint16` LE, `1 W`) | BLE-only (not displayed on the IC4 LCD). Derive 3s/10s rolling power, Normalized Power, FTP zones, kJ work, and optional calibration factor (Experiment 3). |
| **Calories** | Broadcast directly | `0x2AD2` bytes 13–14 (`uint16` LE, `1 kcal`) | Matches console `Calories`. `Energy/hr` (bytes 15–16) and `Energy/min` (byte 17) are always `0`. Prefer Watch HR Active Energy (Experiment 4) or kJ estimate once Watch integration is added. |
| **Heart Rate** | Broadcast if armband paired / Watch primary | `0x2AD2` byte 18 (`uint8`, `1 bpm`) and `0x180D`/`0x2A37` | `0` when unpaired (console displays `P`). Primary source will be Apple Watch `HKWorkoutSession` (Experiment 4). |
| **Elapsed / Moving Time** | Derive in app | Not present in `0x2AD2` flags | Bit 11 (`Elapsed Time`) is `0`. Track wall-clock elapsed time and moving time (`cadence > 0`) in app. |

---

## 2. Device Identity & Advertisement Data

Captured from LightBlue (`14:29:36.654`):

- **Advertised Local Name:** `IC Bike`
- **Connectable:** `Yes`
- **Device Information (`0x180A`):**
  - Manufacturer Name String (`0x2A29`): `Nautilus,Inc`
  - Model Number String (`0x2A24`): `IC Bike`
  - Hardware Revision String (`0x2A27`): `IC Bike 2019`
  - Firmware Revision String (`0x2A26`): `V1.2 21031801`
  - Software Revision String (`0x2A28`): `YM...` *(partially obscured behind LightBlue tab bar in capture)*
  - PnP ID (`0x2A50`): Read
- **Advertised Service UUIDs:**
  - `0x180A` (Device Information)
  - `0x1816` (Cycling Speed and Cadence)
  - `0x1818` (**falsely advertised** — Cycling Power Service is **not** present in the GATT table)
  - `0x1826` (Fitness Machine Service — **enables iOS CoreBluetooth background scanning/reconnection** for Experiment 8)
- **Advertised Service Data (`0x1826`):** `0x012000`
  - Byte 0 (`0x01`): Flags bit 0 = `Fitness Machine Available`
  - Bytes 1–2 (`0x20 0x00` LE = `0x0020`): Machine type bit 5 = `Indoor Bike`

---

## 3. Full GATT Service & Characteristic Inventory

| Service UUID | Name | Characteristics | Properties & Observed Value |
|---|---|---|---|
| `0x180A` | Device Information | `0x2A29`, `0x2A24`, `0x2A27`, `0x2A26`, `0x2A28`, `0x2A50` | Read strings + PnP ID (see §2) |
| `0x180D` | Heart Rate | `0x2A37` Heart Rate Measurement<br>`0x2A38` Body Sensor Location | Notify<br>Read |
| `0x1816` | Cycling Speed and Cadence (CSC) | `0x2A5B` CSC Measurement<br>`0x2A5C` CSC Feature<br>`0x2A5D` Sensor Location | Notify<br>Read → `0x0300` (claims wheel + crank)<br>Read *(no `0x2A55` SC Control Point)* |
| `0x1826` | Fitness Machine (FTMS) | `0x2ACC` Fitness Machine Feature<br>`0x2AD2` Indoor Bike Data<br>`0x2AD3` Training Status<br>`0x2AD6` Supported Resistance Level Range<br>`0x2AD9` Fitness Machine Control Point<br>`0x2ADA` Fitness Machine Status | Read → `0x8642000000000000` (see below)<br>Notify (19 bytes @ ~1 Hz, flags `0x0374`)<br>Read/Notify → `0x010D` (`0x0D` = Manual Mode / Quick Start)<br>Read → `0x0A0004010A00` (`min 1.0`, `max 26.0`, `inc 1.0` at `0.1` res; ignored by `0x2AD2`)<br>Indicate, Write, Write without Response<br>Notify |
| `0xFFF0` | Proprietary Telemetry | `0xFFF1`<br>`0xFFF2` | Notify (35-byte framed TLV @ ~5 Hz)<br>Write, Write without Response |
| `02F00000-0000-0000-0000-00000000FE00` | Vendor OTA Update | `...FF03`<br>`OTA Response`<br>`...FF00`<br>`...FF01` | Read<br>Notify, Read<br>Read<br>Write, Write without Response *(do not write)* |

### `0x2ACC` Fitness Machine Feature Decode
- Raw: `0x8642000000000000` (two little-endian `uint32` bitmasks)
- **Fitness Machine Features:** `0x00004286`
  - Bit 1: Cadence Supported
  - Bit 2: Total Distance Supported
  - Bit 7: Resistance Level Supported
  - Bit 9: Expended Energy Supported
  - Bit 14: Power Measurement Supported
- **Target Setting Features:** `0x00000000` (read-only; no remote resistance/ERG control)

---

## 4. FTMS `0x2AD2` Byte Layout & Raw Captures

All multi-byte values are **little-endian**. Flags bytes `74 03` decode to `0x0374`:
- Bit 0 (`More Data`) = `0` → **Instantaneous Speed IS present** (inverted per FTMS spec)
- Bit 2 (`0x0004`) = `1` → Instantaneous Cadence
- Bit 4 (`0x0010`) = `1` → Total Distance
- Bit 5 (`0x0020`) = `1` → Resistance Level
- Bit 6 (`0x0040`) = `1` → Instantaneous Power
- Bit 8 (`0x0100`) = `1` → Expended Energy (Total Energy, Energy/hr, Energy/min)
- Bit 9 (`0x0200`) = `1` → Heart Rate

| Bytes | Field | Type | Resolution / Actual Unit |
|---|---|---|---|
| `0–1` | Flags | `uint16` | `0x0374` (`74 03` LE) |
| `2–3` | Instantaneous Speed | `uint16` | `0.01 km/h` (spec-compliant) |
| `4–5` | Instantaneous Cadence | `uint16` | `0.5 RPM` (spec-compliant) |
| `6–8` | Total Distance | `uint24` | **`0.001 mi` in `MI` mode** (non-spec; spec expects `1 m`) |
| `9–10` | Resistance Level | `sint16` | Raw `0–100` integer (matches console `Level`) |
| `11–12` | Instantaneous Power | `sint16` | `1 W` (spec-compliant) |
| `13–14` | Total Energy | `uint16` | `1 kcal` (matches console `Calories`) |
| `15–16` | Energy per Hour | `uint16` | Observed as always `0` |
| `17` | Energy per Minute | `uint8` | Observed as always `0` |
| `18` | Heart Rate | `uint8` | `1 bpm` (`0` when no HR strap paired) |

### Representative Raw Packet Captures

| State / Timestamp | Raw Hex (19 bytes) | Speed | Cadence | `dist_raw` | Resistance | Power | kcal | HR |
|---|---|---|---|---|---|---|---|---|
| **Low res / steady** (`14:30:47.995`) | `0x74038C0562006E000000001700030000000000` | `14.20 km/h` | `49.0 RPM` | `110` | `0` | `23 W` | `3` | `0` |
| **Low res / steady** (`14:30:48.985`) | `0x7403C805680070000000001900030000000000` | `14.80 km/h` | `52.0 RPM` | `112` | `0` | `25 W` | `3` | `0` |
| **Low res / steady** (`14:30:49.945`) | `0x7403E6056A0073000000001A00030000000000` | `15.10 km/h` | `53.0 RPM` | `115` | `0` | `26 W` | `3` | `0` |
| **Low res banner** (`14:31:xx`) | `0x740322066E0099000000001C00040000000000` | `15.70 km/h` | `55.0 RPM` | `153` | `0` | `28 W` | `4` | `0` |
| **Higher res / lower RPM** (`14:47:08.004`) | `0x74034A0B6A0042000020007700010000000000` | `28.90 km/h` | `53.0 RPM` | `66` | `32` | `119 W` | `1` | `0` |
| **Higher res / lower RPM** (`14:47:08.994`) | `0x74037C0B52004C000022005300010000000000` | `29.40 km/h` | `41.0 RPM` | `76` | `34` | `83 W` | `1` | `0` |
| **Higher res / lower RPM** (`14:47:09.984`) | `0x7403CE0952004C000022005300010000000000` | `25.10 km/h` | `41.0 RPM` | `76` | `34` | `83 W` | `1` | `0` |
| **Higher res banner** (`14:47:3x`) | `0x7403F8073A00A5000024003300030000000000` | `20.40 km/h` | `29.0 RPM` | `165` | `36` | `51 W` | `3` | `0` |
| **Console-comparison** (`15:03:27.025`) | `0x7403DA07760046010005003000080000000000` | `20.10 km/h` | `59.0 RPM` | `326` | `5` | `48 W` | `8` | `0` |
| **Console-comparison** (`15:03:28.015`) | `0x7403D40894004A010005004000080000000000` | `22.60 km/h` | `74.0 RPM` | `330` | `5` | `64 W` | `8` | `0` |
| **Console-comparison** (`15:03:29.035`) | `0x7403380992004E010005004700080000000000` | `23.60 km/h` (`14.66 mph`) | `73.0 RPM` | `334` | `5` | `71 W` | `8` | `0` |
| **Stopped / idle** (`14:47:57.024`–`58.973`) | `0x740300000000C0000040000000040000000000` | `0.00 km/h` | `0.0 RPM` | `192` *(frozen)* | `64` *(live)* | `0 W` | `4` *(frozen)* | `0` |

**Console LCD photo** (EXIF timestamp `15:03:39`, 10 seconds after the `15:03:29.035` packet while slowing down):
- `Time`: `1:41`
- `Calories`: `9` *(+1 kcal from `8` over 10s)*
- `Speed`: `7.5 MI` *(decelerating from `14.66 mph`)*
- `Dist.`: `0.36 MI`
- `Level`: `5` *(exact match to `0x0005`)*
- `Pulse`: `P` *(unpaired)*

**Notification rate & stopped behavior:**
- Fires steadily at **~1 Hz** (0.96–1.02 s intervals).
- When pedaling stops, speed/cadence/power drop cleanly to `0`, `dist_raw` and `kcal` freeze, `resistance` remains live (`64` confirmed visually on the console), and 1 Hz notifications continue.

---

## 5. Critical Firmware Quirks & Secondary Services

### Total Distance `0.001 mi` Unit Bug
When the console is set to `MI`, the IC4 puts its internal **milli-mile** (`0.001 mi`) odometer directly into FTMS `Total Distance` while still sending `Instantaneous Speed` in spec-compliant `0.01 km/h`:

1. **Console LCD proof (`15:03:29` → `15:03:39`):**
   - If `dist_raw = 334` were spec meters (`0.208 mi`), reaching `0.36 MI` (`579 m`) in 10 seconds while slowing from `14.7 mph` to `7.5 mph` would require averaging **55 mph**.
   - As milli-miles (`0.334 mi`), 10 seconds of coasting/slowing at ~`9–10 mph` adds `+0.026 mi` → **`0.360 MI`**, matching the LCD.
2. **Cross-check against integrated `0x2AD2` speed across sessions:**

| Window | `Δdist_raw` | Integrated `0x2AD2` Speed | Meters / raw unit |
|---|---|---|---|
| Session 1 (`14:30:46–49`, 3s) | `+8` | `11.96 m` | **`1.50`** |
| Session 1 → banner (~14.5s) | `+38` | `62.03 m` | **`1.63`** |
| Session 3 (`15:03:26–29`, 3s) | `+10` | `17.26 m` | **`1.73`** |
| Session 3 (`15:03:27–29`, 2s) | `+8` | `12.42 m` | **`1.55`** |

Every window centers on **`1.609344 m/unit`** (`1 mile / 1000`), not `1.000 m/unit`.

**Recommended app handling:**
- Auto-detect the unit during the first ~15 seconds of pedaling by comparing integrated speed against `Δdist_raw`:
  $$\text{scale} = \frac{\int v_{\text{m/s}}\,dt}{\Delta d_{\text{raw}}} \approx \begin{cases} 1.0 & \text{meters (KM mode)} \\ 1.609344 & \text{milli-miles (MI mode)} \end{cases}$$

### Counter Resets Across Sleep & Burst Updates
- Between `14:33:55` (`dist_raw = 459`, `kcal = 12`) and `14:47:07` (`dist_raw = 66`, `kcal = 1`), the bike slept and reset both cumulative counters to `0`.
- `dist_raw` occasionally advances in bursts rather than every packet (e.g., `66 → 66 → 76 → 76` across `14:47:07–09`).
- **App rule:** Accumulate positive deltas and reset the baseline whenever `new < prev` so mid-ride pauses/sleep cycles never erase workout totals.

### Power-Derived Virtual Speed
Across all 8 captured `(resistance, cadence, power, speed)` points (23 W to 119 W), speed depends on power rather than cadence alone (`Res 0 @ 70 RPM, 43 W → 19.1 km/h` vs. `Res 64 @ 26 RPM, 71 W → 23.6 km/h`), closely fitting:
$$\text{speed}_{\text{km/h}} \approx 4.55 \times W^{0.38}$$

### CSC `0x2A5B` — Broken Wheel Revolutions (Do Not Use for Distance)
`0x2A5C` returns `0x0300` (claiming both wheel and crank support), but `0x2A5B` wheel data is unusable:

| Timestamp | Raw Hex | `wheel_revs` | `wheel_time` (`1/1024 s`) | `crank_revs` | `crank_time` (`1/1024 s`) |
|---|---|---|---|---|---|
| `14:33:23.815` | `0x03490F01007A6405105B81` | `69449` | `25722` | `4101` | `33115` |
| `14:33:24.805` | `0x034A0F01009F6406107884` | `69450` (`+1`) | `25759` (`+37`) | `4102` (`+1`) | `33912` (`+797`) |
| `14:33:25.765` | `0x034B0F0100C46407109587` | `69451` (`+1`) | `25796` (`+37`) | `4103` (`+1`) | `34709` (`+797`) |

- `crank_revs` synthesizes `+1/s` with `Δcrank_time = 797` ticks (`77.1 RPM` — usable cadence fallback).
- `wheel_revs` also increments only `+1/s` regardless of speed, with `Δwheel_time = +37` ticks (~`1660` wheel RPM — roughly a 10× firmware unit bug). Skip CSC for distance.

### Proprietary `0xFFF1` TLV Format (Redundant)
Streams a 35-byte framed TLV packet at **~5 Hz** (`0xF2` start byte, length-tag-value entries, XOR checksum of payload, `0xF4` end byte).

- `14:33:55.015`: `0xF2032076070523CB01000003240C000325460003262B0003270000023004023300D8F4` (`xor = 0xD8`)
- `14:47:37.584`: `0xF2032038090523B00000000324040003251A0003264700032740000230040233009AF4` (`xor = 0x9A`)

| Tag | Size | Value (LE) | Example `14:33:55` | Example `14:47:37` |
|---|---|---|---|---|
| `0x20` | `u16` | Speed (`0.01 km/h`) | `1910` (`19.10 km/h`) | `2360` (`23.60 km/h`) |
| `0x23` | `u32` | Total Distance (same unit as `0x2AD2`) | `459` | `176` |
| `0x24` | `u16` | Total Energy (`1 kcal`) | `12` | `4` |
| `0x25` | `u16` | Cadence (`1 RPM` — coarser than `0x2AD2`) | `70` | `26` |
| `0x26` | `u16` | Power (`1 W`) | `43` | `71` |
| `0x27` | `u16` | Resistance (`0–100`) | `0` | `64` |
| `0x30` | `u8` | Status/state byte | `0x04` | `0x04` |
| `0x33` | `u8` | Heart rate (`0` when unpaired) | `0` | `0` |

`0xFFF1` exposes **no extra fields** beyond standard FTMS `0x2AD2` and has lower cadence resolution (`1 RPM` vs. `0.5 RPM`). The app only needs standard FTMS `0x2AD2`.

---

## 6. Impact on Downstream Experiments & Open Checks

- **Experiment 2 (Distance calibration):** Verify the exact `1.609344` milli-mile scaling over a 10-minute ride against the console `MI` odometer, and test whether switching the console to `KM` changes `0x2AD2` `Total Distance` to meters. Drop CSC wheel revolutions as a backup path.
- **Experiment 3 (Power sanity):** The IC4 console LCD does **not** display watts, so focus on FTMS watts repeatability, responsiveness, and power-curve calibration rather than LCD-vs-FTMS watts comparison.
- **Experiment 7 (Fitness+ rebroadcast):** Confirms no GATT `0x1818` Cycling Power Service exists despite `0x1818` appearing in advertisements — Apple Watch cannot read IC4 watts natively.
- **Experiment 8 (Robustness):** `0x1826` is advertised (good for iOS CoreBluetooth background scanning/reconnect). Remaining minor checks: measure the exact bike sleep/disconnect timeout duration, and verify delta accumulation across reconnect resets.
