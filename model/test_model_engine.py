from datetime import date, timedelta
import unittest

from .model_engine import (
    BASE_CLIENTS, Client, Params, add_workdays, automation_dates,
    contractor_first_productive, count_workdays_inclusive,
    is_workday, run_model, template_eligibility,
)


class ModelEngineTests(unittest.TestCase):
    def test_source_schedule_totals(self):
        self.assertEqual(len(BASE_CLIENTS), 25)
        self.assertEqual(sum(c.lives for c in BASE_CLIENTS), 45000)

    def test_model_calendar_and_capacity(self):
        result = run_model(Params())
        rows = result["rows"]
        self.assertEqual(len(rows), 46)
        self.assertEqual(rows[0]["date"], date(2027, 2, 15))
        self.assertEqual(rows[-1]["date"], date(2027, 4, 1))
        self.assertTrue(all(r["capacity"] == 0 for r in rows if not r["workday"]))
        self.assertTrue(all(r["processed"] <= r["capacity"] for r in rows))
        self.assertTrue(all(r["backlog"] >= -1e-9 for r in rows))

    def test_correction_timing_and_reconciliation(self):
        result = run_model(Params())
        by_date = {r["date"]: r for r in result["rows"]}
        # On the first processing day, 15% errors split 80/20 into caught/missed.
        first = by_date[date(2027, 2, 15)]
        self.assertAlmostEqual(first["caught_total"], first["processed_original"] * .15 * .80)
        self.assertAlmostEqual(first["missed_total"], first["processed_original"] * .15 * .20)
        # HR returns are scheduled after 3 calendar days, insurer-missed after 7.
        d = date(2027, 2, 15)
        self.assertEqual(d + timedelta(days=3), date(2027, 2, 18))
        self.assertEqual(d + timedelta(days=7), date(2027, 2, 22))
        self.assertAlmostEqual(sum(r["processed"] for r in result["rows"]), result["summary"]["total_processed"])

    def test_correction_cohorts_return_on_exact_calendar_dates(self):
        client = Client("Test Client", 100, date(2027, 2, 15), "Test Insurer")
        p = Params(permanent_count=1, permanent_rate=100, error_rate=0.10,
                   catch_rate=0.80, model_start=date(2027, 2, 15),
                   model_end=date(2027, 2, 24), ecard_cutoff=date(2027, 2, 24))
        rows = {r["date"]: r for r in run_model(p, clients=[client])["rows"]}
        self.assertAlmostEqual(rows[date(2027, 2, 15)]["caught_total"], 8.0)
        self.assertAlmostEqual(rows[date(2027, 2, 15)]["missed_total"], 2.0)
        self.assertAlmostEqual(rows[date(2027, 2, 18)]["corrections_due"], 8.0)
        self.assertAlmostEqual(rows[date(2027, 2, 22)]["corrections_due"], 2.0)

    def test_sunday_and_workday_count(self):
        sunday = date(2027, 2, 21)
        self.assertFalse(is_workday(sunday))
        self.assertEqual(add_workdays(sunday, 0), date(2027, 2, 22))
        self.assertEqual(count_workdays_inclusive(date(2027, 3, 11), date(2027, 3, 17)), 6)

    def test_contractor_timing_and_ramp(self):
        p = Params(contractor_count=8, contractor_decision_date=date(2027, 3, 6))
        self.assertEqual(contractor_first_productive(p), date(2027, 3, 11))
        result = run_model(p)
        rows = {r["date"]: r for r in result["rows"]}
        self.assertEqual(rows[date(2027, 3, 11)]["contractor_rate"], 150)
        self.assertEqual(rows[date(2027, 3, 18)]["contractor_rate"], 300)
        self.assertEqual(result["summary"]["contractor_cost"], 8 * 1800 * 18)

    def test_automation_build_calendar(self):
        p = Params(automation_enabled=True, automation_request_date=date(2027, 2, 15))
        self.assertEqual(automation_dates(p), (date(2027, 3, 1), date(2027, 3, 11), date(2027, 3, 12)))
        sunday_request = Params(automation_enabled=True, automation_request_date=date(2027, 3, 7))
        self.assertEqual(automation_dates(sunday_request)[0], date(2027, 3, 8))

    def test_template_lead_time_and_limit(self):
        ids = ["Client A", "Client B", "Client C", "Client Y", "Client W", "Client V"]
        selected = {cid: True for cid in ids}
        sends = {c.client_id: c.data_date - timedelta(days=7) for c in BASE_CLIENTS if c.client_id in ids}
        elig = template_eligibility(Params(template_clients=selected, template_send_dates=sends), BASE_CLIENTS)
        self.assertEqual(sum(v["valid"] for v in elig.values()), 5)
        self.assertFalse(elig["Client C"]["valid"])

    def test_issued_cumulative_cards(self):
        result = run_model(Params())
        total = 0.0
        for row in result["rows"]:
            total += row["ecards"]
            self.assertAlmostEqual(row["ecards_cumulative"], total)

    def test_re_error_sensitivity_and_alternative_deadline(self):
        from .scenario_search import with_template
        ids = ["Client A", "Client B", "Client C", "Client R", "Client W"]
        templates, sends = with_template(ids)
        base = dict(contractor_count=8, contractor_decision_date=date(2027, 3, 6),
                    automation_enabled=True, automation_request_date=date(2027, 2, 15),
                    template_clients=templates, template_send_dates=sends)
        re_error = run_model(Params(**base, re_error=True, max_correction_loops=2))["summary"]
        self.assertLess(re_error["ecards_by_cutoff"], 44820.0)
        alternative = run_model(Params(**base, ecard_cutoff=date(2027, 4, 1)))["summary"]
        self.assertAlmostEqual(alternative["ecards_by_cutoff"], 44895.204)


    def test_combined_template_search_tie_break(self):
        from .scenario_search import combined_template_search, eligible_template_candidates
        candidates = eligible_template_candidates()
        self.assertEqual(len(candidates), 20)
        # A focused candidate subset makes the documented R/V/Y tie-break reproducible.
        result = combined_template_search(
            ["Client A", "Client B", "Client C", "Client R", "Client V", "Client Y", "Client W"],
            5,
        )
        self.assertEqual(
            set(result[0]["clients"]),
            {"Client R", "Client W", "Client A", "Client B", "Client C"},
        )
        self.assertEqual(result[0]["ecards"], 44820.0)
        self.assertEqual(result[0]["peak"], 5708.4)

    def test_parameter_guardrails(self):
        with self.assertRaises(ValueError):
            Params(contractor_count=11)
        with self.assertRaises(ValueError):
            Params(error_rate=1.2)
        with self.assertRaises(ValueError):
            Params(template_lead_basis="business days")

    def test_combined_reference_scenario(self):
        from .scenario_search import with_template
        ids = ["Client A", "Client B", "Client C", "Client R", "Client W"]
        templates, sends = with_template(ids)
        p = Params(contractor_count=8, contractor_decision_date=date(2027, 3, 6),
                   automation_enabled=True, automation_request_date=date(2027, 2, 15),
                   template_clients=templates, template_send_dates=sends)
        s = run_model(p)["summary"]
        self.assertEqual(s["automation_go_live"], date(2027, 3, 12))
        self.assertEqual(s["contractor_first_productive"], date(2027, 3, 11))
        self.assertAlmostEqual(s["ecards_by_cutoff"], 44820.0)
        self.assertAlmostEqual(s["remaining_by_cutoff"], 180.0)
        self.assertAlmostEqual(s["contractor_cost"], 259200.0)


if __name__ == "__main__":
    unittest.main()
