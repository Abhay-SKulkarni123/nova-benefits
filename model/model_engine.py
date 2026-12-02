from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from math import floor
from typing import Dict, Iterable, List, Optional, Tuple

MODEL_START = date(2027, 2, 15)
MODEL_END = date(2027, 4, 1)
BASE_DEADLINE_ECARD = date(2027, 3, 31)
ALT_DEADLINE_ECARD = date(2027, 4, 1)
AUTOMATION_EARLIEST_START = date(2027, 3, 1)


@dataclass(frozen=True)
class Client:
    client_id: str
    lives: int
    data_date: date
    insurer: str


BASE_CLIENTS: Tuple[Client, ...] = (
    Client("Client D", 950, date(2027, 2, 15), "Insurer 3"),
    Client("Client E", 650, date(2027, 2, 16), "Insurer 1"),
    Client("Client F", 900, date(2027, 2, 17), "Insurer 1"),
    Client("Client G", 1150, date(2027, 2, 18), "Insurer 1"),
    Client("Client H", 800, date(2027, 2, 19), "Insurer 2"),
    Client("Client I", 1000, date(2027, 2, 22), "Insurer 4"),
    Client("Client J", 800, date(2027, 2, 23), "Insurer 4"),
    Client("Client K", 1000, date(2027, 2, 24), "Insurer 3"),
    Client("Client L", 850, date(2027, 2, 25), "Insurer 4"),
    Client("Client M", 700, date(2027, 2, 26), "Insurer 4"),
    Client("Client N", 600, date(2027, 2, 27), "Insurer 3"),
    Client("Client O", 500, date(2027, 3, 1), "Insurer 3"),
    Client("Client P", 750, date(2027, 3, 2), "Insurer 2"),
    Client("Client Q", 400, date(2027, 3, 3), "Insurer 2"),
    Client("Client R", 1100, date(2027, 3, 4), "Insurer 2"),
    Client("Client S", 1050, date(2027, 3, 5), "Insurer 1"),
    Client("Client T", 900, date(2027, 3, 6), "Insurer 3"),
    Client("Client U", 450, date(2027, 3, 9), "Insurer 4"),
    Client("Client V", 1100, date(2027, 3, 10), "Insurer 3"),
    Client("Client W", 700, date(2027, 3, 11), "Insurer 4"),
    Client("Client X", 550, date(2027, 3, 12), "Insurer 3"),
    Client("Client Y", 1100, date(2027, 3, 13), "Insurer 1"),
    Client("Client A", 12000, date(2027, 3, 18), "Insurer 2"),
    Client("Client B", 9000, date(2027, 3, 20), "Insurer 1"),
    Client("Client C", 6000, date(2027, 3, 22), "Insurer 2"),
)


@dataclass
class Params:
    model_start: date = MODEL_START
    model_end: date = MODEL_END
    total_lives: int = 45000
    client_count: int = 25
    permanent_count: int = 6
    permanent_rate: float = 300.0
    error_rate: float = 0.15
    catch_rate: float = 0.80
    template_error_rate: float = 0.06
    template_limit: int = 5
    template_lead_days: int = 7
    template_lead_basis: str = "Calendar"
    correction_days: int = 3
    endorsement_days: int = 4
    ecard_days: int = 1
    contractor_limit: int = 10
    contractor_count: int = 0
    contractor_decision_date: Optional[date] = None
    contractor_delay_days: int = 5
    contractor_ramp_days: int = 6
    contractor_ramp_pct: float = 0.50
    contractor_full_rate: float = 300.0
    contractor_cost_per_day: float = 1800.0
    contractor_cost_end: date = date(2027, 3, 31)
    automation_enabled: bool = False
    automation_request_date: Optional[date] = None
    automation_build_days: int = 10
    automation_rate: float = 450.0
    automation_absolute_450: bool = False
    ecard_cutoff: date = BASE_DEADLINE_ECARD
    last_safe_upload: date = date(2027, 3, 26)
    re_error: bool = False
    max_correction_loops: int = 1
    template_clients: Dict[str, bool] = field(default_factory=dict)
    template_send_dates: Dict[str, Optional[date]] = field(default_factory=dict)
    scenario_name: str = "Baseline"

    def __post_init__(self) -> None:
        if self.model_end < self.model_start:
            raise ValueError("model_end must be on or after model_start")
        for name in ("permanent_count", "contractor_limit", "contractor_count", "template_limit", "template_lead_days", "correction_days", "endorsement_days", "ecard_days", "contractor_delay_days", "contractor_ramp_days", "automation_build_days", "max_correction_loops"):
            if getattr(self, name) < 0:
                raise ValueError(f"{name} must be non-negative")
        if self.contractor_count > self.contractor_limit:
            raise ValueError("contractor_count cannot exceed contractor_limit")
        for name in ("error_rate", "catch_rate", "template_error_rate", "contractor_ramp_pct"):
            value = getattr(self, name)
            if not 0 <= value <= 1:
                raise ValueError(f"{name} must be between 0 and 1")
        for name in ("permanent_rate", "contractor_full_rate", "contractor_cost_per_day", "automation_rate"):
            if getattr(self, name) < 0:
                raise ValueError(f"{name} must be non-negative")
        if self.template_lead_basis not in {"Calendar", "Working"}:
            raise ValueError("template_lead_basis must be 'Calendar' or 'Working'")


def daterange(start: date, end: date) -> List[date]:
    days = (end - start).days
    return [start + timedelta(days=i) for i in range(days + 1)]


def is_workday(d: date) -> bool:
    return d.weekday() != 6


def workday_on_or_after(d: date) -> date:
    return d + timedelta(days=1) if d.weekday() == 6 else d


def add_workdays(d: date, n: int) -> date:
    if n < 0:
        raise ValueError("n must be non-negative")
    start = workday_on_or_after(d)
    return start + timedelta(days=n + ((n + start.weekday()) // 6))


def count_workdays_inclusive(start: date, end: date) -> int:
    if end < start:
        return 0
    return sum(1 for d in daterange(start, end) if is_workday(d))


def count_workdays_exclusive(start: date, end: date) -> int:
    if end <= start:
        return 0
    return sum(1 for d in daterange(start + timedelta(days=1), end - timedelta(days=1)) if is_workday(d))


def automation_dates(p: Params) -> Tuple[Optional[date], Optional[date], Optional[date]]:
    if not p.automation_enabled or p.automation_request_date is None:
        return None, None, None
    raw_start = max(p.automation_request_date, AUTOMATION_EARLIEST_START)
    day1 = workday_on_or_after(raw_start)
    day10 = add_workdays(day1, max(p.automation_build_days - 1, 0))
    go_live = add_workdays(day10, 1)
    return day1, day10, go_live


def contractor_first_productive(p: Params) -> Optional[date]:
    if p.contractor_count <= 0 or p.contractor_decision_date is None:
        return None
    return workday_on_or_after(p.contractor_decision_date + timedelta(days=p.contractor_delay_days))


def template_eligibility(p: Params, clients: Iterable[Client]) -> Dict[str, dict]:
    selected = [c for c in clients if p.template_clients.get(c.client_id, False)]
    selected_order = {c.client_id: i + 1 for i, c in enumerate(selected)}
    out: Dict[str, dict] = {}
    for c in clients:
        send = p.template_send_dates.get(c.client_id)
        rank = selected_order.get(c.client_id)
        selected_flag = bool(p.template_clients.get(c.client_id, False))
        lead_ok = False
        lead_used = None
        if send is not None:
            if p.template_lead_basis == "Working":
                lead_used = count_workdays_exclusive(send, c.data_date)
            else:
                lead_used = (c.data_date - send).days
            lead_ok = lead_used >= p.template_lead_days
        valid = selected_flag and lead_ok and rank is not None and rank <= p.template_limit
        out[c.client_id] = {
            "selected": selected_flag,
            "rank": rank,
            "send_date": send,
            "lead_used": lead_used,
            "lead_ok": lead_ok,
            "valid": valid,
            "effective_error_rate": p.template_error_rate if valid else p.error_rate,
        }
    return out


def run_model(p: Params, clients: Iterable[Client] = BASE_CLIENTS) -> dict:
    clients = tuple(clients)
    dates = daterange(p.model_start, p.model_end)
    eligibility = template_eligibility(p, clients)
    build_day1, build_day10, go_live = automation_dates(p)
    first_productive = contractor_first_productive(p)

    scheduled: Dict[date, List[dict]] = {}
    queue: List[dict] = []
    rows: List[dict] = []
    ecard_events: List[dict] = []
    bad_events: List[dict] = []
    ecard_by_origin: Dict[str, float] = {}
    seq = 0
    cumulative_uploads = 0
    cumulative_processed = 0
    total_cost = 0.0
    contractor_productive_days = 0
    selected_template_clients = [c for c in clients if eligibility[c.client_id]["valid"]]

    for d in dates:
        for c in clients:
            if c.data_date == d:
                seq += 1
                queue.append(
                    {
                        "ready": d,
                        "type": "Original",
                        "group": "Template" if eligibility[c.client_id]["valid"] else "NonTemplate",
                        "client_id": c.client_id,
                        "origin_id": c.client_id,
                        "error_rate": eligibility[c.client_id]["effective_error_rate"],
                        "attempt": 0,
                        "remaining": float(c.lives),
                        "seq": seq,
                    }
                )

        new_original = sum(c.lives for c in clients if c.data_date == d)
        corrections_due = 0.0
        if d in scheduled:
            for cohort in scheduled.pop(d):
                seq += 1
                cohort["seq"] = seq
                corrections_due += cohort["remaining"]
                queue.append(cohort)

        queue.sort(
            key=lambda x: (
                x["ready"],
                0 if x["type"] == "Correction" else 1,
                x["attempt"],
                0 if x["group"] == "Template" else 1,
                x["seq"],
            )
        )

        workday = is_workday(d)
        automation_live = go_live is not None and d >= go_live
        permanent_rate = p.automation_rate if automation_live else p.permanent_rate
        permanent_capacity = p.permanent_count * permanent_rate if workday else 0.0

        contractor_ramp_day = 0
        contractor_rate = 0.0
        contractor_capacity = 0.0
        contractor_cost = 0.0
        if first_productive is not None and d >= first_productive and d <= p.contractor_cost_end:
            contractor_ramp_day = count_workdays_inclusive(first_productive, d)
            if automation_live:
                ramp_rate = p.automation_rate if p.automation_absolute_450 else p.automation_rate * p.contractor_ramp_pct
                full_rate = p.automation_rate
            else:
                ramp_rate = p.contractor_full_rate * p.contractor_ramp_pct
                full_rate = p.contractor_full_rate
            contractor_rate = ramp_rate if contractor_ramp_day <= p.contractor_ramp_days else full_rate
            if workday:
                contractor_capacity = p.contractor_count * contractor_rate
                contractor_cost = p.contractor_count * p.contractor_cost_per_day
                if contractor_cost > 0:
                    contractor_productive_days += 1
                    total_cost += contractor_cost

        capacity = floor(permanent_capacity + contractor_capacity + 1e-9)
        available = sum(x["remaining"] for x in queue)
        processed_total = min(available, float(capacity))
        remaining_capacity = processed_total

        caught_original_tpl = 0.0
        caught_original_non = 0.0
        caught_corr_tpl = 0.0
        caught_corr_non = 0.0
        missed_original_tpl = 0.0
        missed_original_non = 0.0
        missed_corr_tpl = 0.0
        missed_corr_non = 0.0
        clean_original = 0.0
        clean_correction = 0.0
        clean_by_origin: Dict[str, float] = {}
        processed_original = 0.0
        processed_correction = 0.0
        processed_corr1 = 0.0
        processed_corr2 = 0.0

        for cohort in queue:
            if remaining_capacity <= 0:
                break
            take = min(cohort["remaining"], remaining_capacity)
            if take <= 0:
                continue
            cohort["remaining"] -= take
            remaining_capacity -= take
            attempt = cohort["attempt"]
            apply_error = cohort["type"] == "Original" or (p.re_error and attempt < p.max_correction_loops)
            if apply_error:
                caught = take * cohort["error_rate"] * p.catch_rate
                missed = take * cohort["error_rate"] * (1.0 - p.catch_rate)
            else:
                caught = 0.0
                missed = 0.0
            clean = take - caught - missed
            if clean > 0:
                clean_by_origin[cohort["origin_id"]] = clean_by_origin.get(cohort["origin_id"], 0.0) + clean
            if cohort["type"] == "Original":
                processed_original += take
                if cohort["group"] == "Template":
                    caught_original_tpl += caught
                    missed_original_tpl += missed
                else:
                    caught_original_non += caught
                    missed_original_non += missed
                clean_original += clean
            else:
                processed_correction += take
                if attempt == 1:
                    processed_corr1 += take
                else:
                    processed_corr2 += take
                if cohort["group"] == "Template":
                    caught_corr_tpl += caught
                    missed_corr_tpl += missed
                else:
                    caught_corr_non += caught
                    missed_corr_non += missed
                clean_correction += clean

            if caught > 0 and attempt < p.max_correction_loops:
                ret = d + timedelta(days=p.correction_days)
                scheduled.setdefault(ret, []).append(
                    {
                        "ready": ret,
                        "type": "Correction",
                        "group": cohort["group"],
                        "client_id": cohort["client_id"],
                        "origin_id": cohort["origin_id"],
                        "error_rate": cohort["error_rate"],
                        "attempt": attempt + 1,
                        "remaining": caught,
                    }
                )
            if missed > 0 and attempt < p.max_correction_loops:
                ret = d + timedelta(days=p.endorsement_days + p.correction_days)
                scheduled.setdefault(ret, []).append(
                    {
                        "ready": ret,
                        "type": "Correction",
                        "group": cohort["group"],
                        "client_id": cohort["client_id"],
                        "origin_id": cohort["origin_id"],
                        "error_rate": cohort["error_rate"],
                        "attempt": attempt + 1,
                        "remaining": missed,
                    }
                )

        queue = [x for x in queue if x["remaining"] > 1e-9]
        good_uploads = clean_original + clean_correction
        bad_uploads = missed_original_tpl + missed_original_non + missed_corr_tpl + missed_corr_non
        total_uploads = good_uploads + bad_uploads
        caught_total = caught_original_tpl + caught_original_non + caught_corr_tpl + caught_corr_non
        missed_total = bad_uploads

        if good_uploads > 0:
            ecard_date = d + timedelta(days=p.endorsement_days + p.ecard_days)
            endorsement_date = d + timedelta(days=p.endorsement_days)
            ecard_events.append(
                {
                    "upload_date": d,
                    "endorsement_date": endorsement_date,
                    "ecard_date": ecard_date,
                    "count": good_uploads,
                }
            )
            if ecard_date <= p.ecard_cutoff:
                for origin_id, amount in clean_by_origin.items():
                    ecard_by_origin[origin_id] = ecard_by_origin.get(origin_id, 0.0) + amount
        if bad_uploads > 0:
            bad_events.append(
                {
                    "upload_date": d,
                    "rejection_date": d + timedelta(days=p.endorsement_days),
                    "count": bad_uploads,
                }
            )
        cumulative_uploads += total_uploads
        cumulative_processed += processed_total

        backlog = sum(x["remaining"] for x in queue)
        awaiting_hr = sum(
            x["remaining"] for day_list in scheduled.values() for x in day_list
        )
        awaiting_insurer = 0.0
        for ev in ecard_events:
            if ev["upload_date"] <= d < ev["endorsement_date"]:
                awaiting_insurer += ev["count"]
            elif ev["endorsement_date"] <= d < ev["ecard_date"]:
                awaiting_insurer += ev["count"]
        for ev in bad_events:
            if ev["upload_date"] <= d < ev["rejection_date"]:
                awaiting_insurer += ev["count"]

        rows.append(
            {
                "date": d,
                "workday": workday,
                "new_original": float(new_original),
                "corrections_due": corrections_due,
                "caught_total": caught_total,
                "caught_original_tpl": caught_original_tpl,
                "caught_original_non": caught_original_non,
                "caught_corr_tpl": caught_corr_tpl,
                "caught_corr_non": caught_corr_non,
                "missed_total": missed_total,
                "missed_original_tpl": missed_original_tpl,
                "missed_original_non": missed_original_non,
                "missed_corr_tpl": missed_corr_tpl,
                "missed_corr_non": missed_corr_non,
                "processed_original": processed_original,
                "processed_correction": processed_correction,
                "processed_corr1": processed_corr1,
                "processed_corr2": processed_corr2,
                "clean_original": clean_original,
                "clean_correction": clean_correction,
                "permanent_capacity": permanent_capacity,
                "contractor_count": p.contractor_count if contractor_capacity > 0 else 0,
                "contractor_ramp_day": contractor_ramp_day,
                "contractor_rate": contractor_rate if contractor_capacity > 0 else 0.0,
                "contractor_capacity": contractor_capacity,
                "contractor_cost": contractor_cost,
                "automation_live": automation_live,
                "capacity": capacity,
                "available": available,
                "processed": processed_total,
                "backlog": backlog,
                "awaiting_hr": awaiting_hr,
                "awaiting_insurer": awaiting_insurer,
                "good_uploads": good_uploads,
                "bad_uploads": bad_uploads,
                "total_uploads": total_uploads,
                "cumulative_uploads": cumulative_uploads,
                "cumulative_processed": cumulative_processed,
                "ecards_cumulative": 0.0,
            }
        )

    ecards_by_date: Dict[date, float] = {}
    endorsements_by_date: Dict[date, float] = {}
    rejections_by_date: Dict[date, float] = {}
    for ev in ecard_events:
        ecards_by_date[ev["ecard_date"]] = ecards_by_date.get(ev["ecard_date"], 0.0) + ev["count"]
        endorsements_by_date[ev["endorsement_date"]] = endorsements_by_date.get(ev["endorsement_date"], 0.0) + ev["count"]
    for row in rows:
        if row["bad_uploads"] > 0:
            rd = row["date"] + timedelta(days=p.endorsement_days)
            rejections_by_date[rd] = rejections_by_date.get(rd, 0.0) + row["bad_uploads"]
        row["endorsements"] = endorsements_by_date.get(row["date"], 0.0)
        row["ecards"] = ecards_by_date.get(row["date"], 0.0)
        row["rejections"] = rejections_by_date.get(row["date"], 0.0)

    # This is an issuance-date cumulative, not an upload-date cumulative.
    issued_to_date = 0.0
    for row in rows:
        issued_to_date += row["ecards"]
        row["ecards_cumulative"] = issued_to_date

    ecards_by_cutoff = sum(v for k, v in ecards_by_date.items() if k <= p.ecard_cutoff)
    ecards_after_cutoff = sum(v for k, v in ecards_by_date.items() if k > p.ecard_cutoff)
    peak = max(rows, key=lambda r: r["backlog"]) if rows else None
    last_upload = max((r["date"] for r in rows if r["total_uploads"] > 1e-9), default=None)
    last_backlog_day = max((r["date"] for r in rows if r["backlog"] > 1e-9), default=None)
    days_with_backlog = sum(1 for r in rows if r["backlog"] > 1e-9)
    last_arrival_with_completion = max(
        (c.data_date for c in clients if ecard_by_origin.get(c.client_id, 0.0) > 0),
        default=None,
    )

    summary = {
        "scenario": p.scenario_name,
        "total_lives": sum(c.lives for c in clients),
        "client_count": len(clients),
        "ecards_by_cutoff": ecards_by_cutoff,
        "ecards_after_cutoff": ecards_after_cutoff,
        "remaining_by_cutoff": sum(c.lives for c in clients) - ecards_by_cutoff,
        "deadline_met": ecards_by_cutoff >= sum(c.lives for c in clients) - 1e-9,
        "last_upload": last_upload,
        "last_backlog_day": last_backlog_day,
        "days_with_backlog": days_with_backlog,
        "peak_backlog": peak["backlog"] if peak else 0.0,
        "peak_backlog_date": peak["date"] if peak else None,
        "total_processed": sum(r["processed"] for r in rows),
        "total_uploaded": sum(r["total_uploads"] for r in rows),
        "total_good_uploads": sum(r["good_uploads"] for r in rows),
        "total_bad_uploads": sum(r["bad_uploads"] for r in rows),
        "total_caught": sum(r["caught_total"] for r in rows),
        "total_missed": sum(r["missed_total"] for r in rows),
        "permanent_capacity": sum(r["permanent_capacity"] for r in rows),
        "contractor_capacity": sum(r["contractor_capacity"] for r in rows),
        "contractor_cost": total_cost,
        "contractor_productive_days": contractor_productive_days,
        "contractor_first_productive": first_productive,
        "automation_day1": build_day1,
        "automation_day10": build_day10,
        "automation_go_live": go_live,
        "template_clients": [c.client_id for c in selected_template_clients],
        "template_error_reduction": sum(
            c.lives * (p.error_rate - p.template_error_rate)
            for c in selected_template_clients
        ),
        "last_safe_upload": p.ecard_cutoff - timedelta(days=p.endorsement_days + p.ecard_days),
        "last_safe_error_caught": p.ecard_cutoff
        - timedelta(days=p.endorsement_days + p.ecard_days + p.correction_days),
        "last_safe_error_missed": p.ecard_cutoff
        - timedelta(days=p.endorsement_days * 2 + p.ecard_days + p.correction_days),
        "latest_arrival_with_completion": last_arrival_with_completion,
        "ecards_by_origin": ecard_by_origin,
    }
    return {"rows": rows, "summary": summary, "eligibility": eligibility, "ecard_events": ecard_events}
