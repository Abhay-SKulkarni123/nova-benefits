# Phase 1 validation evidence

## Result

**PASS.** The Python engine passed 12 automated tests. The delivered recalculated workbook has zero formula errors across all six sheets, and all 26 formula-driven integrity checks pass.

## Independent reconciliation

The workbook's daily outputs were compared with the Python engine for all 46 calendar dates. There were 782 numeric field comparisons and zero differences above 0.000001. The fields include arrivals, processed records, backlog, permanent and contractor capacity, total capacity, uploads, insurer events, e-cards, cumulative e-cards, pending HR returns, pending insurer responses, and contractor cost.

See `daily-reconciliation.csv` for the date-level comparison and `formula-audit.csv` for the sheet-by-sheet formula audit.

## Unit tests

Run from the repository root:

```bash
python -m unittest model.test_model_engine -v
```

The 12 tests cover the 25-client/45,000-life schedule, 46-day model calendar, Sunday capacity, daily capacity limits, exact correction-return timing, contractor start and ramp, contractor cost, automation build dates, HR-template eligibility and cap, cumulative e-card issuance, re-error sensitivity, alternative 1 April cutoff, and parameter guardrails.

## Active Phase 2 scenario

The validated active scenario uses **8 contractors**, a **6 March** hiring decision, **15 February** automation request, and HR templates for **Clients A, B, C, R and W**. Contractors become productive on 11 March; automation goes live on 12 March. Cost is ₹259,200 through 31 March. The model produces **44,820 e-cards by 31 March**, leaving **180 without cards** by that date. This does **not** meet the 31 March target.

The 180-life shortfall is concentrated in Client B (108 lives) and Client C (72 lives). The proposed second-pass pre-upload QA is an operational Plan B, not a quantified model lever or guaranteed recovery.

If the 1 April cutoff interpretation is selected, the same scenario produces 44,895.44 e-cards by 1 April, leaving 104.56. Do not round this expected-value simulation into a claim of full coverage.

## Live-input tests

Three workbook copies were recalculated after changing inputs. All three had zero formula errors:

- Re-error sensitivity: `Re-error sensitivity = Yes`, `Maximum correction loops = 2`; workbook recalculated successfully and all checks passed.
- Alternative deadline: changed deadline interpretation to 1 April; model recalculated to 44,895.44 e-cards. The diagnostic check flags the old manually entered last-safe-upload date until the user updates it from 26 March to the calculated 27 March.
- Working-day template lead: model recalculated; the template eligibility checks correctly flag selected templates whose send dates were only seven calendar days before data. Users must move the send dates earlier to satisfy seven working days.

These failed diagnostic checks are intentional input-consistency warnings, not formula errors.

## Important modeling boundary

The workbook uses expected-value fractional record counts when applying percentage error rates. It is suitable for planning and scenario comparison, not a literal person-level roster. The operational plan should translate expected volumes to integer records and confirm the exact insurer and HR cutoffs before execution.
