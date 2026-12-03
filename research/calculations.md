# Calculations and model results

**Scope:** source arithmetic, approved conventions and validated outputs from the Phase 1 Python engine and recalculated workbook. Source facts and modelling assumptions are identified separately.

**Source:** `reference/Nova-Benefits.pdf` (8 pages).

## Source arithmetic and approved-convention calculations

| ID | Calculation | Formula | Result | Status |
|---|---|---|---|---|
| C1 | Client count | Count schedule rows | **25 clients** | Verified against source schedule |
| C2 | Total lives | Sum scheduled lives | **45,000 lives** | Verified against source schedule |
| C3 | Permanent daily validation capacity | 6 × 300 | **1,800 records per working day** | Source arithmetic |
| C4 | Straight-through upload-to-e-card time | 4 calendar days + 1 calendar day | **5 calendar days from upload to e-card** | Source arithmetic; U3 applies the base cutoff convention |
| C5 | Caught-error return time | Given turnaround | **3 calendar days** | Source input |
| C6 | Missed-error return after original upload | 4 + 3 calendar days | **7 calendar days** | Source arithmetic; excludes revalidation and subsequent insurer processing |
| C7 | Initial error counts under U2 | 45,000 × 15%; then 80% caught | **6,750 erroneous; 5,400 caught; 1,350 missed** | Calculated under approved assumption 1 record = 1 life |
| C8 | Contractor productivity under U4 | 300 × 50%; 300 × 100% | **150/day during ramp; 300/day after ramp** | Calculated under approved convention |
| C9 | HR-template effect | 15% − 6% | **9 percentage-point reduction** | Source arithmetic |
| C10 | Automated full productivity | Given rate | **450 records per associate per working day** | Source input |
| C11 | Contractor daily cost | Given rate | **₹1,800 per contractor per working day** | Source input |

## Validated recommended scenario

| Item | Model result |
|---|---:|
| Contractors | 8 |
| Hiring decision deadline | 6 March 2027 |
| First productive day | 11 March 2027 |
| HR template clients | A, B, C, R and W |
| Automation request | 15 February 2027 |
| Automation go-live | 12 March 2027 |
| Contractor cost through 31 March | **₹259,200** |
| E-cards by 31 March | **44,820** |
| Lives without e-card by 31 March | **180** |
| Last upload date in the model | 30 March 2027 |
| Peak backlog | **5,708.4 records on 18 March** |

The recommended scenario does **not** meet the 45,000-life deadline by itself. The residual exposure is 180 lives.

## Contractor-count comparison

| Contractors | E-cards by 31 March | Lives without e-card | Contractor cost |
|---:|---:|---:|---:|
| 6 | 44,777.86 | 222.14 | ₹194,400 |
| 7 | 44,816.30 | 183.70 | ₹226,800 |
| 8 | 44,820.00 | 180.00 | ₹259,200 |
| 9 | 44,820.00 | 180.00 | ₹291,600 |
| 10 | 44,820.00 | 180.00 | ₹324,000 |

Eight contractors are the minimum tested count that reaches the maximum modelled result by the cutoff. Adding a ninth or tenth contractor increases cost without improving the modelled e-card count.

## Five-day-late hiring sensitivity

If the contractor decision slips from 6 March to 11 March:
- First productive day moves from 11 March to 16 March.
- Forecast e-cards fall to **44,630.80**.
- Forecast lives without e-card rise to **369.20**.
- Contractor cost becomes **₹201,600**.
- Peak backlog rises to **9,489.50 records on 22 March**.
- Last upload moves to 31 March.

## HR-template selection

The model evaluates all **15,504** five-client combinations among the 20 clients eligible under the approved seven-calendar-day lead-time convention. Multiple combinations tie on the modelled e-card result. Clients **A, B, C, R and W** are the selected tie-break set; it is not uniquely optimal.

Latest send dates:
- Client R: 25 February 2027.
- Client W: 4 March 2027.
- Client A: 11 March 2027.
- Client B: 13 March 2027.
- Client C: 15 March 2027.

## Automation comparison

With eight contractors and the selected templates, automation:
- Adds **334.08 expected e-cards** by 31 March versus the same plan without automation (44,485.92 without automation vs 44,820.00 with automation; peak backlog 10,660.70 vs 5,708.40).
- Reduces peak backlog by **4,952.30 records**.
- Advances the last upload from 1 April to 30 March.

The assignment does not specify automation development cost. Approval should therefore be conditional on confirming delivery capacity and cost.

## Residual risk and Plan B

The 180-life residual is attributable in the model to:
- Client B: **108 lives**.
- Client C: **72 lives**.

Plan B is targeted second-pass pre-upload QA for Clients B and C, with same-day HR correction requests and a goal of clean corrected data early enough to revalidate and upload by the 26 March base-case last safe upload. This is an operational proposal, **not** a quantified model lever, a guaranteed recovery or a claim that all errors will be detected.

## Part A — last arrival date for an errored record

Base-case rule: U3 requires the e-card by **31 March 2027**. A clean upload becomes an e-card after four calendar days to endorsement plus one calendar day to issuance, so the last safe clean upload is **26 March 2027** (`26 Mar + 4 + 1 = 31 Mar`). Corrections enter the processing queue on their return date; Sunday capacity is zero, so a Sunday return would wait for the next working day.

| Error path | Calendar arithmetic from the last safe upload | Last safe arrival | Engine verification |
|---|---|---|---|
| Caught by Nova | `26 Mar − 3 calendar days = 23 Mar` | **23 March 2027** | An isolated 100-record run arriving 23 Mar is caught, returns on 26 Mar, is revalidated/uploaded on 26 Mar and produces the e-card on 31 Mar. The same run arriving 24 Mar returns/uploads on 27 Mar and the e-card falls on 1 Apr, after the base cutoff. |
| Missed by Nova | `26 Mar − 4 calendar days to rejection − 3 calendar days to HR return = 19 Mar` | **19 March 2027** | An isolated 100-record run arriving 19 Mar is uploaded with an error that day, is rejected on 23 Mar, returns from HR on 26 Mar, is revalidated/uploaded on 26 Mar and produces the e-card on 31 Mar. The same run arriving 20 Mar returns/uploads on 27 Mar and the e-card falls on 1 Apr. |

If the detection path is unknown, use **19 March 2027** as the conservative intake cutoff because the missed-error path has the longer turnaround. Both cutoff paths return on Friday 26 March, so neither relies on a Sunday upload.

These dates are not mental-arithmetic additions only. `model/model_engine.py` reports `last_safe_error_caught = 2027-03-23` and `last_safe_error_missed = 2027-03-19`, and the recalculated workbook's `Results` sheet stores the same two dates. The 27 March alternative would shift both cutoffs by one calendar day but is not the approved base case.

## Validation evidence

The corrected workbook was recalculated and saved in Microsoft Excel 16.0 and compared against the Python engine; the earlier LibreOffice comparison is retained in the validation evidence.

- Python tests: **13/13 passed**.
- Calendar simulated: **46 days**.
- Daily engine/workbook comparisons: **782**.
- Daily comparison mismatches above tolerance: **0**.
- Workbook formula errors: **0** across the model sheets.
- Workbook integrity checks: **26/26 passed**.

See `capacity-model/validation/README.md`, `engine-validation.json`, `daily-reconciliation.csv`, `formula-audit.csv`, `scenario-results.csv` and `scenario-comparison.csv` for the detailed evidence.

## Interpretation notes

1. U2 (one record per life) and U4 (contractor full rate equals 300/day) are approved conventions, not explicit source facts.
2. Percentage-based error flows can produce fractional expected records/lives in scenario comparisons. These are planning expectations, not literal partial people.
3. The model's last upload date is a queue outcome, not a guarantee that every uploaded record will result in an active e-card by 1 April.
4. The base e-card cutoff is 31 March, giving 26 March as the last safe upload under the approved five-calendar-day turnaround convention. The 27 March scenario is an alternative only.
