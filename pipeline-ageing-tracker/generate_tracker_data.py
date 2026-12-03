#!/usr/bin/env python3
"""Generate Pipeline Ageing Tracker data from the engine (traceable, no synthetic records)."""
from __future__ import annotations

import csv
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from model.model_engine import BASE_CLIENTS, Params, run_model
from model.scenario_search import with_template


def build_active_params() -> Params:
    ids = ["Client A", "Client B", "Client C", "Client R", "Client W"]
    templates, sends = with_template(ids)
    return Params(
        contractor_count=8,
        contractor_decision_date=date(2027, 3, 6),
        automation_enabled=True,
        automation_request_date=date(2027, 2, 15),
        template_clients=templates,
        template_send_dates=sends,
        scenario_name="Combined recommended",
    )


def main() -> None:
    p = build_active_params()
    res = run_model(p)
    rows = res["rows"]
    summary = res["summary"]

    # Cohort summary: by client arrival (operational view)
    cohort_rows = []
    for c in BASE_CLIENTS:
        cohort_rows.append(
            {
                "client": c.client_id,
                "lives": int(c.lives),
                "data_expected": c.data_date.isoformat(),
                "insurer": c.insurer,
                "template_used": bool(p.template_clients.get(c.client_id)),
                "template_send": p.template_send_dates.get(c.client_id).isoformat()
                if p.template_send_dates.get(c.client_id)
                else "",
            }
        )

    residual_clients = [
        {
            "client": c.client_id,
            "remaining": c.lives - summary["ecards_by_origin"].get(c.client_id, 0.0),
        }
        for c in BASE_CLIENTS
    ]
    residual_clients = [r for r in residual_clients if r["remaining"] > 0.5]
    residual_clients.sort(key=lambda r: r["remaining"], reverse=True)

    out = {
        "generated_by": "model.model_engine.run_model (Params: combined recommended)",
        "assumptions_notes": [
            "Calendar-day ageing for timers; Sunday has no processing capacity (operational).",
            "Counts are expected values from percentage assumptions (not literal people) unless stated otherwise.",
            "Stage labels are derived from engine outputs (queues/backlog components), not per-record IDs.",
        ],
        "active_scenario": {
            "total_lives": summary["total_lives"],
            "contractors": p.contractor_count,
            "contractor_decision_date": p.contractor_decision_date.isoformat() if p.contractor_decision_date else None,
            "contractor_first_productive": summary["contractor_first_productive"].isoformat()
            if summary["contractor_first_productive"]
            else None,
            "templates": summary["template_clients"],
            "automation_request": p.automation_request_date.isoformat() if p.automation_request_date else None,
            "automation_go_live": summary["automation_go_live"].isoformat() if summary["automation_go_live"] else None,
            "contractor_cost_inr": summary["contractor_cost"],
            "ecards_by_2027_03_31": summary["ecards_by_cutoff"],
            "lives_without_ecard_by_2027_03_31": summary["remaining_by_cutoff"],
            "deadline_met": summary["deadline_met"],
            "last_upload": summary["last_upload"].isoformat() if summary["last_upload"] else None,
            "last_safe_upload": p.last_safe_upload.isoformat(),
            "ecard_cutoff": p.ecard_cutoff.isoformat(),
            "peak_backlog": summary["peak_backlog"],
            "peak_backlog_date": summary["peak_backlog_date"].isoformat() if summary["peak_backlog_date"] else None,
            "residual_clients": residual_clients,
        },
        "daily": [
            {
                "date": r["date"].isoformat(),
                "is_workday": r["workday"],
                "day_arrivals": r["new_original"],
                "processed": r["processed"],
                "backlog_end": r["backlog"],
                "uploads": r["total_uploads"],
                "caught": r["caught_total"],
                "missed": r["missed_total"],
                "good_uploads": r["good_uploads"],
                "bad_uploads": r["bad_uploads"],
                "pending_corrections": r["awaiting_hr"],
                "pending_insurer": r["awaiting_insurer"],
                "endorsements": r["endorsements"],
                "ecards": r["ecards"],
                "ecards_cumulative": r["ecards_cumulative"],
                "total_capacity": r["capacity"],
            }
            for r in rows
        ],
        "cohorts": cohort_rows,
        "totals_check": {
            "sum_client_lives": sum(int(c.lives) for c in BASE_CLIENTS),
            "summary_total_lives": summary["total_lives"],
        },
    }

    base = Path(__file__).resolve().parent
    (base / "tracker-data.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    # Also CSV for quick inspection
    with (base / "daily-tracker.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(list(out["daily"][0].keys()))
        for row in out["daily"]:
            w.writerow([row[k] for k in row.keys()])
    print("wrote", base / "tracker-data.json")
    print("wrote", base / "daily-tracker.csv")


if __name__ == "__main__":
    main()
