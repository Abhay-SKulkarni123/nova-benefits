#!/usr/bin/env python3
"""Shared calculations for the optional Pipeline Ageing Tracker.

All thresholds are configurable management recommendations, not assignment facts.
"""
from __future__ import annotations

from datetime import date, timedelta
from typing import Dict, Iterable


def is_operating_day(day: date) -> bool:
    return day.weekday() != 6


def calendar_days_between(start: date, end: date) -> int:
    return max(0, (end - start).days)


def operating_days_inclusive(start: date, end: date) -> int:
    if end < start:
        return 0
    total = 0
    day = start
    while day <= end:
        total += int(is_operating_day(day))
        day += timedelta(days=1)
    return total


def first_productive_day(decision: date, delay_days: int = 5) -> date:
    target = decision + timedelta(days=delay_days)
    if target.weekday() == 6:
        target += timedelta(days=1)
    return target


def required_daily_rate(
    unprocessed_load: float,
    review_date: date,
    last_processing_date: date,
) -> float:
    """Required Nova processing rate over remaining Monday-Saturday days.

    `unprocessing_load` should include processing backlog plus HR correction work
    that must be revalidated. Insurer/e-card queues are tracked separately because
    extra Nova capacity cannot shorten their fixed turnaround.
    """
    if unprocessed_load <= 0:
        return 0.0
    days = operating_days_inclusive(review_date, last_processing_date)
    if days == 0:
        return float("inf")
    return unprocessed_load / days


def status_from_thresholds(value: float, amber: float, red: float) -> str:
    if red < amber:
        raise ValueError("red threshold must be greater than or equal to amber threshold")
    if value >= red:
        return "RED"
    if value >= amber:
        return "AMBER"
    return "GREEN"


def hiring_trigger(
    required_rate: float,
    current_capacity: float,
    decision_date: date,
    peak_workload_date: date,
    delay_days: int = 5,
) -> Dict[str, object]:
    productive = first_productive_day(decision_date, delay_days)
    rate_gap = max(0.0, required_rate - current_capacity)
    if rate_gap <= 0:
        action = "GREEN: continue normal FIFO processing."
    elif productive <= peak_workload_date:
        action = "RED: initiate extra hiring now; contractors can be productive before the workload peak."
    else:
        action = (
            "RED: required rate exceeds capacity, but hiring lands after the workload peak; "
            "use weekend/extended shifts and targeted QA while escalating approval."
        )
    return {
        "required_rate": required_rate,
        "current_capacity": current_capacity,
        "rate_gap": rate_gap,
        "decision_date": decision_date.isoformat(),
        "first_productive_day": productive.isoformat(),
        "peak_workload_date": peak_workload_date.isoformat(),
        "status": "RED" if rate_gap > 0 else "GREEN",
        "action": action,
    }


def stage_snapshot(day: Dict[str, object], peak_backlog: float) -> Dict[str, Dict[str, object]]:
    amber = max(1800.0, peak_backlog * 0.25)
    red = max(3600.0, peak_backlog * 0.50)
    values = {
        "awaiting_initial_validation": float(day["backlog"]),
        "validation_in_progress": float(day["processed"]),
        "hr_correction_hold": float(day["awaiting_hr"]),
        "insurer_hold": float(day["awaiting_insurer"]),
        "awaiting_ecard": float(day.get("endorsements", 0.0)),
        "ecard_issued": float(day["ecards_cumulative"]),
    }
    return {
        stage: {
            "value": value,
            "status": status_from_thresholds(value, amber, red),
        }
        for stage, value in values.items()
    }


def ageing_buckets(days_in_stage: Iterable[float]) -> Dict[str, int]:
    buckets = {"0-2": 0, "3-5": 0, "6-10": 0, "10+": 0}
    for value in days_in_stage:
        if value < 3:
            buckets["0-2"] += 1
        elif value <= 5:
            buckets["3-5"] += 1
        elif value <= 10:
            buckets["6-10"] += 1
        else:
            buckets["10+"] += 1
    return buckets
