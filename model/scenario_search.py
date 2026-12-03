from __future__ import annotations

from datetime import date, timedelta
from itertools import combinations
from typing import Dict, List, Tuple

from .model_engine import BASE_CLIENTS, Params, run_model


def fmt(d):
    return d.isoformat() if d else ""


def base_params() -> Params:
    return Params()


def with_template(ids: List[str]) -> Tuple[Dict[str, bool], Dict[str, date]]:
    templates: Dict[str, bool] = {}
    sends: Dict[str, date] = {}
    start = date(2027, 2, 15)
    for c in BASE_CLIENTS:
        if c.client_id in ids:
            templates[c.client_id] = True
            send = c.data_date - timedelta(days=7)
            sends[c.client_id] = send if send >= start else start
    return templates, sends


def contractor_search() -> List[dict]:
    results = []
    for count in range(0, 11):
        for decision_offset in range(0, 42):
            decision = date(2027, 2, 15) + timedelta(days=decision_offset)
            p = base_params()
            p.scenario_name = f"Contractor {count} {decision}"
            p.contractor_count = count
            p.contractor_decision_date = decision
            r = run_model(p)
            s = r["summary"]
            results.append(
                {
                    "count": count,
                    "decision": decision,
                    "ecards": s["ecards_by_cutoff"],
                    "misses": s["remaining_by_cutoff"],
                    "cost": s["contractor_cost"],
                    "peak": s["peak_backlog"],
                    "peak_date": s["peak_backlog_date"],
                }
            )
    return results


def automation_search() -> List[dict]:
    results = []
    for offset in range(0, 42):
        req = date(2027, 2, 15) + timedelta(days=offset)
        p = base_params()
        p.scenario_name = f"Automation {req}"
        p.automation_enabled = True
        p.automation_request_date = req
        r = run_model(p)
        s = r["summary"]
        results.append(
            {
                "request": req,
                "day1": s["automation_day1"],
                "day10": s["automation_day10"],
                "go_live": s["automation_go_live"],
                "ecards": s["ecards_by_cutoff"],
                "misses": s["remaining_by_cutoff"],
                "peak": s["peak_backlog"],
                "peak_date": s["peak_backlog_date"],
            }
        )
    return results


def template_search(candidates: List[str], k: int = 5) -> List[dict]:
    results = []
    baseline_ecards = run_model(base_params())["summary"]["ecards_by_cutoff"]
    for ids in combinations(candidates, k):
        templates, sends = with_template(list(ids))
        p = base_params()
        p.scenario_name = "Template " + ",".join(ids)
        p.template_clients = templates
        p.template_send_dates = sends
        r = run_model(p)
        s = r["summary"]
        results.append(
            {
                "clients": ids,
                "ecards": s["ecards_by_cutoff"],
                "misses": s["remaining_by_cutoff"],
                "saved": s["ecards_by_cutoff"] - baseline_ecards,
                "peak": s["peak_backlog"],
                "peak_date": s["peak_backlog_date"],
            }
        )
    return results


def eligible_template_candidates() -> List[str]:
    """Return all clients that can receive a template with seven calendar days' lead."""
    start = date(2027, 2, 15)
    return [
        c.client_id for c in BASE_CLIENTS
        if (c.data_date - start).days >= 7
    ]


def combined_template_search(candidates: List[str], k: int = 5) -> List[dict]:
    """Search template sets under the recommended 8-contractor + automation plan.

    Rank by e-cards (descending), peak backlog (ascending), total lives covered
    by templates (descending), then earlier template send-date profile.
    """
    results = []
    for ids in combinations(candidates, k):
        templates, sends = with_template(list(ids))
        p = Params(
            contractor_count=8,
            contractor_decision_date=date(2027, 3, 6),
            automation_enabled=True,
            automation_request_date=date(2027, 2, 15),
            template_clients=templates,
            template_send_dates=sends,
            scenario_name="Combined template search",
        )
        summary = run_model(p)["summary"]
        lives_covered = sum(
            c.lives for c in BASE_CLIENTS if c.client_id in ids
        )
        send_profile = tuple(sorted(sends[cid] for cid in ids))
        results.append({
            "clients": ids,
            "ecards": summary["ecards_by_cutoff"],
            "misses": summary["remaining_by_cutoff"],
            "peak": summary["peak_backlog"],
            "peak_date": summary["peak_backlog_date"],
            "last_upload": summary["last_upload"],
            "template_lives": lives_covered,
            "send_profile": send_profile,
        })
    results.sort(
        key=lambda x: (
            -round(x["ecards"], 6),
            round(x["peak"], 6),
            -x["template_lives"],
            x["send_profile"],
            x["clients"],
        )
    )
    return results


if __name__ == "__main__":
    candidates = eligible_template_candidates()
    c = contractor_search()
    c.sort(key=lambda x: (-x["ecards"], x["cost"]))
    print("TOP CONTRACTOR")
    for row in c[:12]:
        print(row)

    a = automation_search()
    a.sort(key=lambda x: (-x["ecards"], x["request"]))
    print("\nTOP AUTOMATION")
    for row in a[:12]:
        print(row)

    t = template_search(candidates, 5)
    t.sort(key=lambda x: -x["ecards"])
    print("\nTOP TEMPLATE")
    for row in t[:12]:
        print(row)
