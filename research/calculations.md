# Calculations

**Scope:** simple calculations supported by the assignment and the approved Phase 0 conventions. This file does **not** contain a baseline outcome, an optimized plan, a last-safe-day model result, a hiring recommendation, or any strategic recommendation.

**Source:** `reference/Nova-Benefits.pdf`.

## Calculation register

| ID | Calculation | Inputs (source) | Formula | Result | Status |
|---|---|---|---|---|---|
| C1 | Client count | 25 schedule rows (p2-3) | Count rows | **25 clients** | Confirmed and verified |
| C2 | Total lives | Client lives in the schedule (p2-3) | Sum of lives | **45,000 lives** | Confirmed and verified |
| C3 | Permanent daily validation capacity | 6 associates (p3); 300 records per associate per day (p3) | 6 × 300 | **1,800 records per working day** | Confirmed |
| C4 | Straight-through upload-to-e-card time | 4 calendar days upload to endorsement (p4); 1 calendar day endorsement to e-card (p4) | 4 + 1 | **5 calendar days from upload to e-card** | Confirmed arithmetic; day-count convention to be applied consistently in Phase 1 |
| C5 | Caught-error return time | Corrected record returns after send-back (p4) | Input | **3 calendar days** | Confirmed input |
| C6 | Missed-error return after original upload | 4 calendar days from upload to rejection (p4); 3 calendar days from rejection to return (p4) | 4 + 3 | **7 calendar days from original upload to corrected record return** | Confirmed arithmetic; excludes revalidation, re-upload, endorsement, and e-card after return |
| C7 | Error counts — approved U2 base convention: 1 record = 1 life | 45,000 lives; 15% error rate; 80% caught (p3) | 45,000 × 0.15; 6,750 × 0.80; 6,750 × 0.20 | **6,750 erroneous records; 5,400 caught; 1,350 missed** | Confirmed under approved U2 convention; `r` alternative not base |
| C8 | Contract associate productivity — approved U4 convention: 100% = 300 records/day | 300 records per associate per day (p3); 50% for first 6 working days; 100% thereafter (p4) | 300 × 0.50; 300 × 1.00 | **150 records/day during ramp; 300 records/day after ramp** | Confirmed under approved U4 convention |
| C9 | HR-template error-rate effect | 15% baseline; 6% with timely template (p4) | 15% − 6% | **9 percentage-point reduction per eligible client** | Confirmed; client selection is deferred |
| C10 | Automation capacity rate | Once live (p4) | Input | **450 records per associate per day** | Confirmed input |
| C11 | Contract staffing cost rate | Contract terms (p4) | Input | **₹1,800 per person per working day** | Confirmed input; total plan cost not calculated |

## Notes on the calculations using approved conventions

- **C7** is shown because the arithmetic is simple. The brief uses “lives” and “records” but does not explicitly state that one record equals one life. U2 was approved as the base convention **1 record = 1 life**, so C7 is calculated under that approved convention. This is an assumption, not a source fact. If records per life differ, the documented `r = records/life` alternative applies.
- **C8** is shown because the brief states 50% and 100% productivity but does not explicitly state the 100% baseline in the contract-associate row. U4 was approved as **100% = 300 records/day**, so C8 uses that approved base convention. This is an assumption, not a source fact.
- **C9** is per eligible client. No aggregate effect is calculated because selecting the five template clients is a Phase 1 decision.
- **C4** and **C6** are arithmetic on the stated turnarounds. They are not baseline or optimized outcomes.

## Explicitly not calculated yet

The following are intentionally deferred to Phase 1:

- Baseline lives without an e-card on 1 April.
- Model-derived last safe upload date. The approved U3 base convention is 26 March 2027; the 27 March alternative is not base.
- Model-derived last safe arrival date for a record that contains an error.
- Chosen-plan lives missed.
- Contract-associate hiring count or total staffing cost.
- HR-template client selection or aggregate error reduction.
- Automation request decision or lives saved versus hiring.
- Queue-priority policy for corrected records.
- Any optimized plan or recommendation.

## Verification

The client count and total lives were independently verified by `research/verify_client_schedule.py`, which re-extracts the schedule from the PDF and compares it with `research/client-schedule.csv`.

Verified output:

```text
PDF pages: 8
PDF schedule rows parsed: 25
PDF total lives: 45,000
CSV rows: 25
CSV total lives: 45,000
CSV matches PDF in order/lives/dates/insurers: True
Result: PASS
```
