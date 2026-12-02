# Phase 1 validation evidence and Phase 2 active scenario

## Result

**PASS.** The independent Python engine passes 13 automated tests. The rebuilt workbook was recalculated with LibreOffice; all six sheets have zero formula errors and all 26 formula-driven integrity checks pass.

## Independent reconciliation

The workbook's daily outputs were compared with the Python engine for all 46 calendar dates. There were 782 numeric field comparisons and zero differences above 0.000001. The compared fields include arrivals, processed records, backlog, permanent and contractor capacity, total capacity, uploads, insurer events, e-cards, cumulative e-cards, pending HR returns, pending insurer responses, and contractor cost.

See `daily-reconciliation.csv` for the date-level comparison and `formula-audit.csv` for the sheet-by-sheet formula audit.

## Unit tests

Run from the repository root:

```bash
python -m unittest model.test_model_engine -v
```

The 13 tests cover the 25-client/45,000-life schedule, 46-day model calendar, Sunday capacity, daily capacity limits, exact correction-return timing, contractor start and ramp, contractor cost, automation build dates, HR-template eligibility and cap, cumulative e-card issuance, re-error sensitivity, alternative 1 April cutoff, parameter guardrails, the combined reference scenario, and the template-search tie-break.

## Active Phase 2 scenario

The validated active scenario uses **8 contractors**, a **6 March** hiring decision, **15 February** automation request, and HR templates for **Clients A, B, C, R and W**. Contractors become productive on 11 March; automation goes live on 12 March. Contractor cost is **₹259,200** through 31 March. The model produces **44,820 e-cards by 31 March**, leaving **180 without cards** by that date. This does **not** meet the 31 March target.

The 180-life shortfall is concentrated in Client B (108 lives) and Client C (72 lives). The proposed second-pass pre-upload QA is an operational Plan B, not a quantified model lever or guaranteed recovery.

## Template selection method

The search evaluates all 20 clients eligible for a seven-calendar-day template lead, or **15,504 five-client combinations**. It ranks combinations by maximum e-cards, then minimum peak backlog, then maximum lives covered by selected templates, and finally the earliest send-date profile. The selected A/B/C/R/W set is the top-ranked combination under these stated tie-breaks. `scenario_search.py` reproduces this search.

## Alternative cutoff interpretation

If an e-card generated on 1 April is accepted, the same scenario produces **44,895.204 expected e-cards**, leaving **104.796 expected lives**. This remains an expected-value simulation and is not a claim of full coverage.

## Important modeling boundary

The workbook uses expected-value fractional record counts when applying percentage error rates. It is suitable for planning and scenario comparison, not a literal person-level roster. The operational plan should translate expected volumes to integer records and confirm the exact insurer and HR cutoffs before execution.
