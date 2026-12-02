# Nova Benefits — Renewal Rush 45K

## Assignment Submission

This repository contains the operational capacity model, implementation recommendations, and employee verification prototype developed for the Nova Benefits Renewal Rush 45K assignment.

The objective is to help Nova process renewals for 25 corporate clients covering approximately 45,000 lives and ensure every eligible member receives an active e-card by **1 April 2027**.

## AI Chat Reference

The following ChatGPT conversation contains the assignment planning, problem analysis, modelling discussions, implementation guidance, and review:

[Complete assignment discussion](https://chatgpt.com/c/6b0ffe25-c584-83e8-9715-2b2bb50a5fe8)

## Repository Contents

| Folder | Contents |
|---|---|
| `model/` | Python capacity model, scenario search, tests, and generated Excel workbook |
| `research/` | Problem understanding, operating rules, assumptions, calculations, and client schedule |
| `capacity-model/validation/` | Model validation outputs, scenario comparisons, reconciliation, and formula audit |
| `decisions/` | Decision log and open questions |
| `submission/` | CEO summary, decisions and Plan B, assumptions, prototype explanation, and submission notes |
| `employee-verification/` | Employee verification prototype and usage notes |

## Recommended Operating Scenario

The recommended scenario from the model is:

| Decision | Recommendation |
|---|---|
| Contractors | 8 |
| Hiring decision deadline | 6 March 2027 |
| First productive day | 11 March 2027 |
| HR validation template clients | A, B, C, R, W |
| Automation request date | 15 February 2027 |
| Automation go-live | 12 March 2027 |
| Contractor cost | ₹2,59,200 |
| Expected e-cards by 31 March | 44,820 |
| Expected lives without e-cards | 180 |

The model indicates that this scenario does **not** fully meet the 31 March operational cutoff. The remaining 180 expected lives require targeted follow-up and escalation rather than being treated as covered.

## Capacity Model

The model simulates daily operational processing across the assignment window and accounts for:

- Six permanent operations associates.
- Contractor hiring lead time and productivity ramp-up.
- Working-day capacity, with Sundays excluded.
- Incoming record errors and Nova's validation process.
- HR correction turnaround and returned-record revalidation.
- Insurer rejection and endorsement timelines.
- E-card generation timelines.
- HR validation templates and their reduced error rate.
- Automation development lead time and increased processing productivity.
- FIFO handling of records and correction backlogs.

The Excel workbook is designed to keep key assumptions and calculations editable so that alternative inputs and scenarios can be tested.

### Run the model

From the repository root:

```bash
python -m unittest model.test_model_engine -v
python -m model.build_workbook
```

The generated workbook is available at:

`model/nova-renewal-capacity-model.xlsx`

## Decisions and Plan B

The recommended operating plan combines contractor capacity, early HR template adoption, and automation.

The model identifies a residual expected shortfall of 180 lives in the recommended scenario. The proposed Plan B is to:

1. Prioritise the affected records and clients for a second-pass pre-upload quality check.
2. Raise targeted correction requests with the relevant HR teams.
3. Track corrected records through revalidation and upload.
4. Reconcile member-level status daily.
5. Escalate records at risk of missing the deadline.
6. Count a member as covered only after the e-card is confirmed.

The Plan B is an operational mitigation proposal, not a guarantee that all remaining e-cards will be issued by the deadline.

## Employee Verification Prototype

The prototype is available in:

`employee-verification/index.html`

To run it, open the HTML file in a browser.

The prototype demonstrates an employee-facing verification flow with:

- Employee information review and correction.
- Dependent addition, editing, and removal.
- Input validation before confirmation.
- Reconfirmation when previously verified information changes.
- CSV export after successful verification.
- Illustrative progress and social-proof elements.

The prototype uses dummy data and is intended to demonstrate the proposed employee experience. It is not connected to live employee, insurer, or Nova Benefits systems.

## Validation and Testing

The project includes automated and reconciliation evidence:

- Python unit tests: **13/13 passed**.
- Workbook checks: **26/26 passed**.
- Engine-to-workbook reconciliation: **782 daily field comparisons**, with zero differences above the configured tolerance.
- Formula audit: no formula errors reported across the audited workbook sheets.

The employee verification prototype was also manually tested for employee-only exports, employee-plus-dependent exports, multiple dependents, missing required information, and invalidation of confirmation after edits.

## Assumptions and Limitations

The model is a planning simulation based on the assignment's operating rules and the documented assumptions in `research/assumptions.md`.

Important modelling assumptions include:

- One record represents one covered life.
- Expected fractional record counts represent modelled averages, not literal partial people.
- Corrected records are assumed to return clean after one correction cycle.
- Contractor productivity is modelled using the documented ramp-up assumptions.
- Automation productivity begins after the assumed development and go-live period.
- The model's projected outcomes depend on the accuracy of input assumptions and timely action by HR teams, staffing, and insurer operations.

Actual execution would require confirmation of staffing availability, HR response times, insurer processing, automation feasibility, and the final operational data.

## Submission Scope

This repository contains the mandatory assignment work:

1. CEO summary.
2. Capacity model.
3. Operational decisions and Plan B.
4. Employee verification prototype and its explanation.
5. Assumptions and AI chat reference.

The command-center and pipeline-ageing tracker is an optional enhancement and is not included in this mandatory submission.

## Repository

[GitHub — Nova Benefits Assignment](https://github.com/Abhay-SKulkarni123/nova-benefits)
