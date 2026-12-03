import json
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from pipeline_ageing import (  # noqa: E402
    ageing_buckets,
    calendar_days_between,
    first_productive_day,
    hiring_trigger,
    is_operating_day,
    operating_days_inclusive,
    required_daily_rate,
    stage_snapshot,
    status_from_thresholds,
)


class PipelineAgeingTests(unittest.TestCase):
    def test_calendar_and_operating_days_respect_sundays(self):
        self.assertEqual(calendar_days_between(date(2027, 3, 19), date(2027, 3, 22)), 3)
        self.assertFalse(is_operating_day(date(2027, 3, 21)))
        self.assertTrue(is_operating_day(date(2027, 3, 20)))
        self.assertEqual(operating_days_inclusive(date(2027, 3, 20), date(2027, 3, 26)), 6)

    def test_required_daily_rate_and_zero_boundary(self):
        rate = required_daily_rate(1800, date(2027, 3, 20), date(2027, 3, 26))
        self.assertEqual(rate, 300)
        self.assertEqual(required_daily_rate(0, date(2027, 3, 20), date(2027, 3, 26)), 0)
        self.assertEqual(required_daily_rate(10, date(2027, 3, 27), date(2027, 3, 26)), float("inf"))

    def test_status_thresholds(self):
        self.assertEqual(status_from_thresholds(100, 1800, 3600), "GREEN")
        self.assertEqual(status_from_thresholds(1800, 1800, 3600), "AMBER")
        self.assertEqual(status_from_thresholds(3600, 1800, 3600), "RED")

    def test_hiring_trigger_respects_lead_time(self):
        useful = hiring_trigger(2000, 1800, date(2027, 3, 6), date(2027, 3, 22))
        self.assertEqual(useful["status"], "RED")
        self.assertEqual(useful["first_productive_day"], "2027-03-11")
        self.assertIn("initiate extra hiring", useful["action"])
        too_late = hiring_trigger(2000, 1800, date(2027, 3, 20), date(2027, 3, 22))
        self.assertIn("hiring lands after the workload peak", too_late["action"])
        self.assertEqual(first_productive_day(date(2027, 3, 20)), date(2027, 3, 25))

    def test_stage_snapshot_and_ageing_buckets(self):
        day = {
            "backlog": 100,
            "processed": 2500,
            "awaiting_hr": 40,
            "awaiting_insurer": 180,
            "endorsements": 30,
            "ecards": 20,
            "ecards_cumulative": 44000,
        }
        snap = stage_snapshot(day, 5708.4)
        self.assertEqual(snap["validation_in_progress"]["status"], "AMBER")
        self.assertEqual(snap["awaiting_initial_validation"]["status"], "GREEN")
        self.assertEqual(snap["awaiting_ecard"]["value"], 30)
        self.assertEqual(snap["ecard_issued"]["value"], 44000)
        self.assertEqual(ageing_buckets([0, 2, 3, 5, 6, 10, 11]), {"0-2": 2, "3-5": 2, "6-10": 2, "10+": 1})

    def test_generated_data_reconciles_with_model_totals(self):
        data = json.loads((Path(__file__).resolve().parent / "tracker-data.json").read_text(encoding="utf-8"))
        self.assertEqual(data["totals_check"]["sum_client_lives"], 45000)
        self.assertEqual(data["totals_check"]["sum_client_lives"], data["totals_check"]["summary_total_lives"])
        self.assertEqual(data["active_scenario"]["total_lives"], 45000)
        self.assertEqual(data["active_scenario"]["ecards_by_2027_03_31"], 44820.0)
        self.assertEqual(data["active_scenario"]["lives_without_ecard_by_2027_03_31"], 180.0)
        residual = {row["client"]: row["remaining"] for row in data["active_scenario"]["residual_clients"]}
        self.assertEqual(set(residual), {"Client B", "Client C"})
        self.assertAlmostEqual(sum(residual.values()), 180.0, places=6)
        self.assertEqual(len(data["daily"]), 46)
        peak = max(row["backlog_end"] for row in data["daily"])
        self.assertAlmostEqual(peak, data["active_scenario"]["peak_backlog"], places=6)


if __name__ == "__main__":
    unittest.main()
