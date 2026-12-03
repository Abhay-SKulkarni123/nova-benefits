# Nova Benefits — Renewal Rush 45K

## Objective and assignment context

Nova must prepare 25 corporate clients covering 45,000 lives for policies starting **1 April 2027**. The assignment wording requires every eligible life to have an active e-card by 1 April; the approved base convention U3 is stricter, committing to e-cards by **31 March 2027** and keeping 1 April only as an alternative. The brief asks for an honest count of the lives that cannot be saved plus a practical plan for them.

This repository contains the editable capacity model, dated operating decisions, employee self-verification prototype, validation evidence and an optional Pipeline Ageing Tracker. The source assignment and private interview guide are deliberately excluded from the public repository.

## Mandatory deliverables

| Deliverable | File |
|---|---|
| Five-sentence CEO summary | [submission/01-CEO-summary.md](submission/01-CEO-summary.md) |
| Capacity model | [model/nova-renewal-capacity-model.xlsx](model/nova-renewal-capacity-model.xlsx) |
| Decisions, budget and Plan B | [submission/02-decisions-and-plan-b.md](submission/02-decisions-and-plan-b.md) |
| Assumptions | [submission/03-assumptions.md](submission/03-assumptions.md) |
| Employee verification prototype | [employee-verification/index.html](employee-verification/index.html) |
| Prototype one-page explanation | [submission/04-prototype-one-page.md](submission/04-prototype-one-page.md) |
| Submission notes and external checklist | [submission/README.md](submission/README.md) |
| Approved convention log | [decisions/decision-log.md](decisions/decision-log.md) |
| Model-backed decision log | [decisions/2-decision-log.md](decisions/2-decision-log.md) |

## Recommended scenario

| Item | Validated recommendation |
|---|---|
| Contractors | **8** |
| Hiring decision date | **6 March 2027** |
| Contractors first productive | **11 March 2027** |
| Automation request | **15 February 2027** |
| Automation go-live | **12 March 2027** |
| HR validation templates | **Clients A, B, C, R and W** |
| Contractor cost through 31 March | **₹259,200** |
| Expected e-cards by 31 March | **44,820** |
| Expected lives without e-cards | **180** |

The five template latest-send dates are R — 25 February, W — 4 March, A — 11 March, B — 13 March and C — 15 March 2027.

The model does **not** fully meet the approved 31 March operational cutoff. The 180-life residual is expected-value exposure, not a literal list of people, and is concentrated in **Client B (108 expected lives)** and **Client C (72 expected lives)**. Adding a ninth or tenth contractor does not improve the modelled e-card count by the cutoff.

## Plan B

Plan B is targeted, not a claim of guaranteed recovery:

1. Assign a named quality lead to Clients B and C before their data arrives.
2. Run a second-pass, exception-focused review of both files before upload.
3. Return identified issues to HR the same day and revalidate corrected records immediately.
4. Reconcile upload, endorsement, rejection, HR correction and e-card status daily.
5. Escalate missed HR or insurer turnaround the same day; do not tell an employee their cover is active until the e-card is confirmed.

The second-pass review is an operational proposal, not a quantified model lever. Its detection rate, staffing cost and client turnaround need confirmation.

## Part A timing answers

Under approved convention U3, the base e-card cutoff is **31 March 2027**, making the last safe clean upload **26 March 2027**. For an errored record:

| Path | Last safe arrival |
|---|---|
| Caught by Nova, 3-calendar-day HR return | **23 March 2027** |
| Missed by Nova, 4-day insurer rejection plus 3-day HR return | **19 March 2027** |
| Detection path unknown — conservative intake cutoff | **19 March 2027** |

Both cutoff paths return on Friday 26 March, so no Sunday upload is assumed. Date arithmetic, engine event checks and cached workbook values are documented in [research/calculations.md](research/calculations.md).

## Repository structure

| Path | Contents |
|---|---|
| [model/](model/) | Python engine, scenario search, test suite and workbook generator |
| [capacity-model/validation/](capacity-model/validation/) | Reconciliation, formula audit and machine-readable validation evidence |
| [research/](research/) | Source interpretation, assumptions, schedule, calculations, traceability and AI collaboration note |
| [decisions/](decisions/) | U1–U11 approvals, open questions and Phase 2 decision log |
| [submission/](submission/) | Reviewer-facing submission documents and external checklist |
| [employee-verification/](employee-verification/) | Local, synthetic-data prototype |
| [pipeline-ageing-tracker/](pipeline-ageing-tracker/) | Optional bonus tracker and its tests |

## Run the model and tests

From the repository root:

```bash
python -m unittest model.test_model_engine -v
python -m model.build_workbook
```

The workbook is [model/nova-renewal-capacity-model.xlsx](model/nova-renewal-capacity-model.xlsx). Inputs, formulas, daily calculations, FIFO ledger, results and checks are kept in separate sheets.

Tracker checks:

```bash
python pipeline-ageing-tracker/test_tracker.py -v
node pipeline-ageing-tracker/test_tracker_ui.js
```

## Run the prototype and optional tracker

The prototype is a local browser demo only. It uses synthetic data and is not connected to Nova, an insurer, an HRIS or any live system.

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/employee-verification/`.

For the optional tracker:

```bash
python pipeline-ageing-tracker/generate_tracker_data.py
python -m http.server 8000
```

Then open `http://localhost:8000/pipeline-ageing-tracker/`. See [pipeline-ageing-tracker/README.md](pipeline-ageing-tracker/README.md) for metrics, thresholds and limitations.

## Validation evidence

| Check | Current evidence |
|---|---|
| Python engine tests | **13/13 passed** |
| Tracker Python tests | **6/6 passed** |
| Tracker date-selector UI tests | **9/9 passed** |
| Workbook integrity checks | **26/26 passed**, Checks tab overall **PASS** |
| Engine-to-workbook reconciliation | **782** daily field comparisons, **0** mismatches above tolerance |
| Maximum observed absolute difference | `7.28e-12` |
| Cached workbook formula errors | **0** |
| Prototype local HTTP smoke check | HTML returned **HTTP 200** |

Detailed evidence is in [capacity-model/validation/README.md](capacity-model/validation/README.md), [engine-validation.json](capacity-model/validation/engine-validation.json), [daily-reconciliation.csv](capacity-model/validation/daily-reconciliation.csv) and [formula-audit.csv](capacity-model/validation/formula-audit.csv).

Automated tests do not replace visual review. A manual visual/responsive browser review of the workbook, prototype and tracker remains a candidate action.

## Assumptions and limitations

The model follows approved conventions U1–U11 in [research/assumptions.md](research/assumptions.md). Key boundaries:

- One record represents one covered life; percentage flows produce fractional expected values, not literal partial people.
- Corrected records return clean after at most one correction loop in the base case; re-error is a sensitivity.
- Sunday has zero operational processing capacity; fixed insurer and HR timers still run in calendar days.
- Contractor ramp, automation go-live and template lead time follow the approved conventions, not alternative interpretations.
- The 27 March upload date and 1 April e-card generation are an alternative, not the approved base.
- The model is a planning simulation. It depends on HR response times, insurer adherence, staffing and automation delivery; it is not a person-level operational ledger.

## Optional Pipeline Ageing Tracker — bonus deliverable

The [Pipeline Ageing Tracker](pipeline-ageing-tracker/index.html) is an optional command-center mockup for the Ops lead. It is generated from the same model outputs and contains no employee-level or personal data.

It recalculates KPIs, stage summary, capacity trigger, actions, trend, cohort ageing and status for the selected review date. The suggested review date is 18 March 2027; invalid dates fall back safely. Full metric definitions, thresholds, owner and review cadence are in [pipeline-ageing-tracker/README.md](pipeline-ageing-tracker/README.md).

## AI collaboration and external checks

The repository records this ChatGPT reference from earlier collaboration work: [AI collaboration reference](https://chatgpt.com/c/6b0ffe25-c584-83e8-9715-2b2bb50a5fe8). Public shareability has **not** been verified, and no replacement URL has been invented.

The [Part C reflection](submission/02-decisions-and-plan-b.md#where-did-you-disagree-with-ai-and-why) currently explains why maximum staffing did not mean maximum modelled outcome. It is labelled **Illustrative — candidate to confirm** until the candidate verifies that the AI actually made the recommendation. Supporting rationale and the existing AI reference are in [research/ai-collaboration-log.md](research/ai-collaboration-log.md); this is not an exported or complete chat transcript.

Before submitting, the candidate must:

- [ ] Confirm the AI chat link opens for the intended recipient and replace it with a genuine shareable link if needed.
- [ ] Confirm whether the illustrative Part C reflection genuinely reflects the AI interaction. If confirmed, remove the illustrative label; if not, keep it marked as an example and leave the genuine-disagreement field pending.
- [ ] Enter the actual assignment email receipt timestamp and the calculated 72-hour deadline in [submission/README.md](submission/README.md).
- [ ] Complete the manual visual/responsive reviews listed above.
- [ ] Confirm all attachments and links are included in one email reply to the assignment recipient.

## Repository

[GitHub — Nova Benefits Assignment](https://github.com/Abhay-SKulkarni123/nova-benefits)
