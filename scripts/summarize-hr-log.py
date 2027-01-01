#!/usr/bin/env python3
"""Summarize an Experiment 4 phone JSONL HR log after a device ride."""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from datetime import datetime
from pathlib import Path


def parse_date(value: str | None) -> datetime | None:
    if not value:
        return None
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def percentile(values: list[float], pct: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    rank = (len(ordered) - 1) * pct
    low = int(rank)
    high = min(low + 1, len(ordered) - 1)
    weight = rank - low
    return ordered[low] * (1 - weight) + ordered[high] * weight


def fmt(value: float | None, digits: int = 1) -> str:
    if value is None:
        return "n/a"
    return f"{value:.{digits}f}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path, help="Path to hr-log-*.jsonl from the phone")
    args = parser.parse_args()

    records = []
    with args.log.open() as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as error:
                print(f"{args.log}:{line_number}: {error}", file=sys.stderr)
                return 1

    hr = [row for row in records if row.get("kind") == "heartRate"]
    stats = [row for row in records if row.get("kind") == "statistics"]
    events = [row for row in records if row.get("kind") not in {"heartRate", "statistics"}]

    sample_ends = [parse_date(row.get("sampleEnd")) for row in hr]
    sample_ends = [stamp for stamp in sample_ends if stamp is not None]
    intervals = [
        (later - earlier).total_seconds()
        for earlier, later in zip(sample_ends, sample_ends[1:])
        if later >= earlier
    ]
    receive_latency = [
        float(row["receiveLatencyMs"])
        for row in hr
        if row.get("receiveLatencyMs") is not None
    ]
    sample_age = [
        float(row["sampleAgeMs"]) for row in hr if row.get("sampleAgeMs") is not None
    ]
    bpms = [float(row["heartRateBPM"]) for row in hr if row.get("heartRateBPM") is not None]
    batched = [row for row in hr if (row.get("batchCount") or 1) > 1]
    gaps = [interval for interval in intervals if interval >= 5]

    print(f"file: {args.log}")
    print(f"records: {len(records)}")
    print(f"heartRate samples: {len(hr)}")
    print(f"statistics updates: {len(stats)}")
    print(f"other events: {len(events)}")
    if bpms:
        print(f"HR bpm min/avg/max: {min(bpms):.0f} / {statistics.mean(bpms):.1f} / {max(bpms):.0f}")
    print(
        "sample interval s median/p95/max: "
        f"{fmt(percentile(intervals, 0.5))} / {fmt(percentile(intervals, 0.95))} / {fmt(max(intervals) if intervals else None)}"
    )
    print(
        "receive latency ms median/p95/max: "
        f"{fmt(percentile(receive_latency, 0.5), 0)} / {fmt(percentile(receive_latency, 0.95), 0)} / {fmt(max(receive_latency) if receive_latency else None, 0)}"
    )
    print(
        "sample age ms median/p95/max: "
        f"{fmt(percentile(sample_age, 0.5), 0)} / {fmt(percentile(sample_age, 0.95), 0)} / {fmt(max(sample_age) if sample_age else None, 0)}"
    )
    print(f"HR samples delivered in a batch: {len(batched)}")
    print(f"sample gaps >= 5 s: {len(gaps)}")
    if stats:
        last = stats[-1]
        print(
            "last builder statistics: "
            f"avg={last.get('averageHeartRateBPM')} "
            f"max={last.get('maxHeartRateBPM')} "
            f"min={last.get('minHeartRateBPM')} "
            f"kcal={last.get('activeEnergyKilocalories')} "
            f"elapsed={last.get('elapsedSeconds')}"
        )
    if events:
        print("events:")
        for row in events:
            label = row.get("eventName") or row.get("kind")
            detail = row.get("detail") or ""
            print(f"  {row.get('receivedAt')}  {label}  {detail}".rstrip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
