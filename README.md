# Nova Benefits — Renewal Rush 45K

Final submission for the Nova Benefits Renewal Rush 45K capacity-planning assignment.

## Executive overview

Nova must prepare **45,000 covered lives across 25 corporate clients** for policies starting on **1 April 2027**. The recommended operating plan combines **8 contractors**, early HR validation templates for five clients, and bulk-validation automation. It forecasts **44,820 e-cards by 31 March 2027** at a contractor cost of **₹259,200**, leaving **180 expected lives** without an e-card by that date.

The plan does not claim full coverage. The residual is concentrated in **Client B (108 expected lives)** and **Client C (72 expected lives)**. The proposed Plan B is a targeted second-pass pre-upload quality check and same-day HR escalation for those two clients, treated as an operational recovery target rather than a guaranteed model outcome.

## Business context and objective

Nova’s renewal operation must validate employee and dependent records, correct errors, obtain insurer endorsement and issue an active e-card before the new policy year begins. The assignment’s operational window starts on **15 February 2027**; policies start on **1 April 2027**.

The assignment requires every eligible life to have an active e-card by 1 April 2027. The approved base convention **U3** is stricter: it commits to e-cards by **31 March 2027**, leaving one day of operational margin. The 1 April e-card generation case is retained only as an alternative scenario.

The core operating constraints are:

- **25 clients and 45,000 lives**, with a stated FIFO default and same-day upload of validated records.
- **Six permanent associates**, each handling 300 records per working day.
- Operations run **Monday to Saturday**; Sunday has zero processing capacity.
- **15% of incoming records contain errors**; Nova catches 80% of them.
- Caught errors return from HR after **3 calendar days**.
- Missed errors are rejected **4 calendar days after upload** and return from HR **3 calendar days later**.
- Insurer endorsement takes **4 calendar days**; e-card generation takes **1 additional calendar day**.
- Contractor capacity, HR validation templates and bulk-validation automation are the available operating levers.

The objective is to maximize the number of active e-cards by the approved cutoff while making the remaining operational risk, decision trade-offs and recovery plan explicit.

## Five-sentence CEO summary

Nova must prepare 45,000 covered lives across 25 corporate clients for policies starting on 1 April 2027, with every eligible person needing an active e-card by the start of the policy year. The validated capacity model recommends approving eight contractors by 6 March, requesting bulk-validation automation on 15 February, and sending HR validation templates to Clients R, W, A, B and C no later than 25 February, 4 March, 11 March, 13 March and 15 March respectively. This plan forecasts 44,820 e-cards by 31 March at a contractor cost of ₹259,200, leaving 180 expected lives without an e-card by that date, concentrated in Clients B and C. We propose a second-pass pre-upload check for those two client files, same-day correction requests to HR and daily member-level escalation, while treating recovery as an operational target rather than a guaranteed model outcome. I am asking leadership to approve the eight-contractor plan and dated client actions, prioritize the automation request subject to confirmation of delivery capacity and cost, and support escalation with Clients B and C until every outstanding e-card is confirmed.

The full summary is also available in [submission/01-CEO-summary.md](submission/01-CEO-summary.md).

## Recommended operating plan

| Decision | Recommendation |
|---|---|
| Contractor hiring | **8 contractors** |
| Hiring decision no later than | **6 March 2027** |
| Contractors first productive | **11 March 2027** |
| Automation request | **15 February 2027** |
| Automation live | **12 March 2027** |
| HR validation templates | **Clients A, B, C, R and W** |
| Contractor cost through 31 March | **₹259,200** |
| Forecast e-cards by 31 March | **44,820** |
| Expected lives without e-card by 31 March | **180** |

### HR validation template schedule

The approved template lead time is **seven calendar days**. Sending a template at least seven days before the client’s data date reduces the modelled error rate from 15% to 6%.

| Client | Lives | Data expected | Send no later than |
|---|---:|---|---|
| Client R | 1,100 | 4 March 2027 | **25 February 2027** |
| Client W | 700 | 11 March 2027 | **4 March 2027** |
| Client A | 12,000 | 18 March 2027 | **11 March 2027** |
| Client B | 9,000 | 20 March 2027 | **13 March 2027** |
| Client C | 6,000 | 22 March 2027 | **15 March 2027** |

The model evaluates all **15,504 five-client combinations** among the 20 clients eligible for a seven-calendar-day lead. Several combinations tie on e-card outcome and peak backlog. Clients **A, B, C, R and W** are a documented tie-break selection: A, B and C are the largest late-arriving cohorts, while W and R add eligible earlier cohorts. The set is defensible, not uniquely optimal.

## Capacity model and scenario comparison

The capacity model simulates the full operating calendar from 15 February to 1 April 2027. It represents daily arrivals, validation capacity, error generation, HR corrections, insurer rejection and endorsement, e-card issuance, template effects, contractor ramp-up and automation availability. The Python engine and Excel workbook are independent implementations of the same operating logic.

### Contractor comparison

All figures below use the same automation request, go-live date and HR-template set.

| Contractors | E-cards by 31 March | Expected lives without e-card | Contractor cost | Peak backlog |
|---:|---:|---:|---:|---:|
| 6 | 44,777.86 | 222.14 | ₹194,400 | 6,608.4 |
| 7 | 44,816.30 | 183.70 | ₹226,800 | 6,158.4 |
| **8** | **44,820.00** | **180.00** | **₹259,200** | **5,708.4** |
| 9 | 44,820.00 | 180.00 | ₹291,600 | 5,258.4 |
| 10 | 44,820.00 | 180.00 | ₹324,000 | 4,808.4 |

Eight contractors are the minimum tested staffing level that reaches the modelled 31 March maximum. The eighth contractor adds **3.70 expected e-cards** over seven and reduces peak backlog by **450 records**. The ninth and tenth contractors reduce peak backlog further but add **no e-cards by the cutoff** and add **₹32,400 and ₹64,800** respectively.

Contractor cost includes 8 people × 18 paid working days × ₹1,800, from 11 March through 31 March inclusive, excluding Sundays. It excludes automation build cost, which the assignment does not specify.

### Automation impact

With eight contractors and the selected templates, automation:

- Raises the 31 March forecast from **44,485.92 to 44,820.00 e-cards**, an incremental **334.08 expected e-cards**.
- Reduces peak backlog from **10,660.70 to 5,708.40 records**, a reduction of **4,952.30**.
- Advances the model’s final queue upload from **1 April to 30 March**.

Automation materially improves throughput and queue clearance, but it does not eliminate the final 180-life error-tail risk. Approval should remain conditional on the product team confirming delivery capacity, implementation effort and cost.

## Deadline analysis

The recommended plan forecasts **44,820 e-cards by 31 March 2027**, leaving **180 expected lives** without an e-card by the approved base cutoff.

| Residual client | Lives | Forecast e-cards | Expected lives without e-card |
|---|---:|---:|---:|
| Client B | 9,000 | 8,892 | **108** |
| Client C | 6,000 | 5,928 | **72** |
| **Total** | **15,000** | **14,820** | **180** |

Both clients receive the HR template, reducing their modelled error rate to 6%. Nova catches 80% of erroneous records, so 20% of residual errors are missed on the first pass. The expected residual is therefore **1.2% of each cohort** (`6% × 20%`), producing 108 expected lives for Client B and 72 for Client C. These are expected values from percentage-based error assumptions, not a literal list of affected people.

### Last safe upload and errored-record arrival dates

Under U3, the last safe clean upload is **26 March 2027**:

`26 March + 4 calendar days to endorsement + 1 calendar day to e-card = 31 March`

An errored record must arrive earlier because it needs a correction cycle before upload.

| Error path | Calculation | Last safe arrival |
|---|---|---:|
| Caught by Nova, 3-day HR return | `26 March − 3 days` | **23 March 2027** |
| Missed by Nova, 4-day insurer rejection plus 3-day HR return | `26 March − 4 days − 3 days` | **19 March 2027** |
| Detection path unknown — conservative cutoff | Earlier of the two paths | **19 March 2027** |

The engine verifies both dates through event sequencing:

- A record arriving **23 March**, caught immediately, returns from HR on **26 March**, is uploaded on **26 March** and produces the e-card on **31 March**. A 24 March arrival slips to **1 April**.
- A record arriving **19 March**, uploaded with an error that day, is rejected on **23 March**, returns from HR on **26 March**, is uploaded again on **26 March** and produces the e-card on **31 March**. A 20 March arrival slips to **1 April**.

Both cutoff paths return on Friday 26 March, so neither relies on a Sunday upload. The engine queues corrections and processes them only on working days; Sunday capacity is zero.

The model’s final queue upload date of **30 March** is a queue-clearing outcome, not the deadline-safe upload date. The base-case deadline-safe upload remains **26 March**. The 27 March upload case is an approved alternative only if an e-card generated on 1 April is accepted.

The full arithmetic and engine evidence are in [research/calculations.md](research/calculations.md).

## Decisions and Plan B

### Why eight contractors

Eight contractors are the lowest tested staffing level that reaches the modelled 31 March maximum of **44,820 e-cards**. They provide enough capacity to clear the general processing queue while limiting contractor cost to **₹259,200**. The eighth contractor delivers only a modest incremental coverage gain, so the decision should be understood as a limited capacity buffer rather than a complete solution to the residual risk.

### Why not nine or ten contractors

Hiring 9 or 10 contractors lowers peak backlog but does not improve the modelled e-card count by the cutoff. The binding constraint is the **error and correction tail in Clients B and C**, not general processing capacity. The additional cost is therefore not justified by the modelled outcome:

- **8 contractors:** 44,820 e-cards, ₹259,200.
- **9 contractors:** 44,820 e-cards, ₹291,600.
- **10 contractors:** 44,820 e-cards, ₹324,000.

Maximum headcount is not automatically the optimal decision when the marginal contractor adds cost without adding e-cards by the deadline.

### Plan B for Clients B and C

The Plan B is a targeted operational control, not a quantified model lever and not a guarantee that all 180 lives will be recovered:

1. Assign a named quality lead to Clients B and C before their data dates.
2. Run a second-pass, exception-focused review of both files before upload, targeting names, dates of birth and dependent completeness.
3. Return identified issues to HR on the same day. For Client B’s 20 March file, target clean corrected data by 23 March; for Client C’s 22 March file, target 25 March.
4. Revalidate and upload corrected records immediately, with **26 March** as the base-case last safe upload.
5. Reconcile member IDs daily across Nova upload, insurer endorsement, rejection, HR correction and e-card issuance.
6. Escalate missed HR returns or insurer turnarounds on the day they occur.
7. Give client HR a member-level exception list showing the affected IDs, issue, owner and next update time.
8. Do not tell an employee their cover is active until the e-card is confirmed.

The second-pass review’s detection effectiveness, staffing requirement and client turnaround must be confirmed in execution. If an issue is discovered only after insurer rejection, expedited HR and insurer handling should be requested, but the standard service levels should not be assumed to shorten automatically.

## Employee verification prototype

### Problem

The assignment identifies employee and dependent data errors, including incorrect dates of birth, missing dependents and misspelt names. A spreadsheet sent by email can be overlooked and creates avoidable back-and-forth between employees, HR and Nova. The prototype turns the check into a short, phone-friendly task completed before HR sends the final file to Nova.

### Workflow and inputs

The employee reviews synthetic profile details, including employee and member identifiers, name and date of birth. The employee can correct personal details, add or remove dependent rows, and enter each dependent’s name, date of birth and relationship. The flow validates required information, asks the employee to review and confirm, and requires reconfirmation if previously verified information changes.

The landing screen uses a clearly labelled sample team-progress indicator. It is fictional demonstration content, not live company or employee data, and it does not expose individual completion status.

### Output and validation

The local prototype exports a CSV with one row per covered person using this demonstration schema:

`member_id, employee_id, member_type, full_name, date_of_birth, relationship, verification_status`

The prototype validates required fields before confirmation and invalidates prior confirmation when relevant data changes. It is a demonstration export, not an approved Nova or insurer integration contract.

### Guardrails and limitations

- Use synthetic data only in the demonstration; never enter real employee or health information.
- Do not request diagnoses, medical history, claims, prescriptions or other health details.
- Do not expose one employee’s profile or dependent information to another employee.
- Do not publish individual completion status or use public shaming.
- In a real deployment, authenticate employees, restrict HR access by role, encrypt data in transit and at rest, define retention/deletion rules, and obtain privacy/legal approval before collecting personal information.
- Do not represent a submitted record as insurer-approved or as proof of active coverage.
- The prototype is a local browser demonstration, not a production deployment or live integration.

The assignment’s baseline incoming error rate is 15%, but the prototype does not claim a proven reduction in that rate. A pilot should compare correction rates and clean-upload time against the existing HR spreadsheet process before setting a reduction target. The model’s 6% error rate for clients using the HR validation template is a separate assignment lever and must not be attributed to this prototype without pilot evidence.

- Prototype: [employee-verification/index.html](employee-verification/index.html)
- Explanation: [submission/04-prototype-one-page.md](submission/04-prototype-one-page.md)

## Optional Pipeline Ageing Tracker

The Pipeline Ageing Tracker is an optional bonus command-center view for the Operations lead. It uses model-generated cohort and queue aggregates to show where renewal records are accumulating, how long they have been waiting, and whether current capacity can clear the remaining work before the e-card deadline.

The tracker is generated from the same capacity engine and active scenario. It contains **no employee-level records, real personal data or synthetic person IDs**. Its suggested review date is **18 March 2027**.

The date selector recalculates every date-dependent section: KPIs, stage summary, capacity trigger, actions, trend, cohort ageing and status. Selecting another model date produces that date’s snapshot; invalid dates fall back safely to the suggested review date.

Metrics include:

- Records received against the 45,000-life control total.
- Open processing backlog.
- Records awaiting HR correction.
- Records awaiting insurer endorsement or rejection.
- Projected lives without an e-card by 31 March.
- Oldest cohort age and calendar days to cutoff.
- Current modelled capacity.
- Required daily rate versus current capacity.

Operational actions include prioritizing FIFO work, escalating overdue HR corrections and insurer exceptions, and targeting error-tail QA. Extra hiring is recommended only if a decision now makes contractors productive before the workload peak; otherwise weekend or extended shifts are the more relevant lever. Insurer and e-card timers are fixed model assumptions and cannot be shortened by extra Nova processing capacity.

The tracker is a decision-support mockup, not a live integrated system. Its thresholds are proposed management rules and must be tuned with actual HR, insurer and QA service levels.

- Tracker: [pipeline-ageing-tracker/index.html](pipeline-ageing-tracker/index.html)
- Documentation: [pipeline-ageing-tracker/README.md](pipeline-ageing-tracker/README.md)

## Assumptions and model limitations

The model separates confirmed assignment facts from approved conventions. U1–U11 are the approved base conventions and do not alter the source facts.

| ID | Approved base convention |
|---|---|
| U1 | Data expected on date D is available at the start of D and can be processed that day, subject to capacity. |
| U2 | One record represents one covered life; base demand is 45,000 records. |
| U3 | E-cards must be generated by 31 March 2027; the base-case last safe upload is 26 March. The 27 March case is an alternative only if 1 April e-card generation is accepted. |
| U4 | A contractor at full productivity handles 300 records per working day; the first six working days are at 50% (150/day). |
| U5 | Automation raises full productivity to 450 records per associate per working day. During contractor ramp-up, the base rate is 225/day, then 450/day after the six-working-day ramp. |
| U6 | HR templates require seven calendar days’ lead time. |
| U7 | Automation build starts on the later of the request date and 1 March 2027. Day one is the first working day on or after that start; ten working days are counted, skipping Sundays; go-live is the next working day. |
| U8 | Contractor pay includes 31 March 2027. |
| U9 | The 72-hour submission clock starts at the actual assignment email receipt timestamp. This is an administrative input, not a capacity-model input. |
| U10 | The prototype CSV uses one row per covered person with fields `member_id, employee_id, member_type, full_name, date_of_birth, relationship, verification_status`. This is a prototype convention, not a confirmed production schema. |
| U11 | Corrected records return clean, with at most one correction loop in the base case. Re-error is a separate sensitivity. |

Important limitations:

- Percentage-based error flows can produce fractional expected records and lives. These are planning expectations, not literal partial people.
- The model is suitable for planning and scenario comparison, not a person-level operational roster.
- The model’s last upload date is a queue outcome; it is not proof that every uploaded record will result in an active e-card by the cutoff.
- Corrected records are assumed to return clean in the base case; the re-error sensitivity is a separate scenario.
- Insurer and e-card turnaround times are fixed assumptions. Extra Nova capacity cannot shorten them.
- The model does not include an automation build cost because the assignment does not specify one.
- The Plan B second-pass review is not quantified. Its detection rate, staffing cost and client turnaround require operational confirmation.
- The 72-hour submission deadline depends on the actual assignment email receipt timestamp and is not used to derive capacity results.

Full assumptions: [submission/03-assumptions.md](submission/03-assumptions.md) and [research/assumptions.md](research/assumptions.md).

## Validation and evidence

The Python engine, Excel workbook and optional tracker have been tested independently.

| Check | Result |
|---|---|
| Python engine tests | **13/13 passed** |
| Pipeline Ageing Tracker Python tests | **6/6 passed** |
| Pipeline Ageing Tracker date-selector UI tests | **9/9 passed** |
| Workbook integrity checks | **26/26 passed**, overall **PASS** |
| Workbook recalculation environment | Microsoft Excel 16.0 |
| Engine-to-workbook reconciliation | **782** daily field comparisons |
| Daily comparison mismatches above tolerance | **0** |
| Maximum observed absolute difference | `7.28e-12` |
| Workbook formula errors | **0** |
| Documentation link audit | **37 Markdown links across 20 files; 33 relative links resolve, 0 broken** |

The **782 comparisons** cover arrivals, processed records, backlog, permanent and contractor capacity, total capacity, uploads, insurer events, e-cards, cumulative e-cards, outstanding HR returns, outstanding insurer responses and contractor cost across all 46 calendar dates.

Automated coverage includes the model calendar, Sunday capacity, daily capacity limits, correction timing, contractor ramp and cost, automation build dates, template eligibility and cap, cumulative e-card issuance, re-error sensitivity, the alternative 1 April cutoff, the combined reference scenario and the template-search tie-break. The tracker tests cover calendar-day ageing, Sunday exclusion, required-rate boundaries, thresholds, contractor lead time, stage snapshots, ageing buckets and UI date-selector behaviour.

These are automated and read-only checks. They do not substitute for a manual visual review of the workbook or browser interfaces, and no manual browser review is claimed as repository evidence.

Detailed evidence: [capacity-model/validation/README.md](capacity-model/validation/README.md), [engine-validation.json](capacity-model/validation/engine-validation.json), [daily-reconciliation.csv](capacity-model/validation/daily-reconciliation.csv), [formula-audit.csv](capacity-model/validation/formula-audit.csv) and [scenario-comparison.csv](capacity-model/validation/scenario-comparison.csv).

## AI collaboration and decision-making

The recorded collaboration reference is the [ChatGPT conversation](https://chatgpt.com/c/6b0ffe25-c584-83e8-9715-2b2bb50a5fe8). Supporting notes are in [research/ai-collaboration-log.md](research/ai-collaboration-log.md). These are project notes, not an exported or complete chat transcript.

The project’s documented critical evaluation concerned maximum staffing. A maximum-capacity option would be to hire all 10 available contractors to maximize processing capacity and reduce deadline risk. The model comparison showed that maximum headcount was not the best decision by the assignment’s objective:

| Contractors | E-cards by 31 March | Contractor cost |
|---:|---:|---:|
| 8 | 44,820 | ₹259,200 |
| 9 | 44,820 | ₹291,600 |
| 10 | 44,820 | ₹324,000 |

The marginal contractor cost rises without improving the modelled e-card outcome. Eight contractors were selected as the minimum tested staffing level that reaches the modelled maximum, with the residual 180 lives addressed through targeted QA and escalation rather than additional general capacity.

This is a documented critical evaluation of an AI-assisted decision. It does not claim a verbatim AI quotation or that a particular AI message occurred. The quantitative validation comes from the Python model and workbook, not from AI independently validating the solution.

## Repository structure

| Path | Contents |
|---|---|
| [submission/](submission/) | CEO summary, decisions and Plan B, assumptions, prototype explanation and submission notes |
| [model/](model/) | Python capacity engine, scenario search, workbook generator and test suite |
| [capacity-model/validation/](capacity-model/validation/) | Reconciliation, formula audit and machine-readable validation evidence |
| [research/](research/) | Source interpretation, assumptions, calculations, traceability and AI collaboration note |
| [decisions/](decisions/) | U1–U11 approvals, open questions and model-backed decision log |
| [employee-verification/](employee-verification/) | Local employee self-verification prototype |
| [pipeline-ageing-tracker/](pipeline-ageing-tracker/) | Optional bonus tracker, generated data, UI and tests |

Key documents:

- [Five-sentence CEO summary](submission/01-CEO-summary.md)
- [Decisions and Plan B](submission/02-decisions-and-plan-b.md)
- [Assumptions](submission/03-assumptions.md)
- [Prototype explanation](submission/04-prototype-one-page.md)
- [Calculations and model results](research/calculations.md)
- [Model-backed decision log](decisions/2-decision-log.md)
- [Capacity model workbook](model/nova-renewal-capacity-model.xlsx)

## Run commands

Run the engine tests:

```bash
python -m unittest model.test_model_engine -v
```

Run the tracker tests:

```bash
python pipeline-ageing-tracker/test_tracker.py -v
node pipeline-ageing-tracker/test_tracker_ui.js
```

Regenerate the Excel workbook:

```bash
python -m model.build_workbook
```

Regenerate the optional tracker data:

```bash
python pipeline-ageing-tracker/generate_tracker_data.py
```

Run the browser deliverables locally:

```bash
python -m http.server 8000
```

Then open:

- `http://localhost:8000/employee-verification/`
- `http://localhost:8000/pipeline-ageing-tracker/`

The prototype and tracker are local demonstrations. Neither is a production deployment or live integration.

## Repository

[GitHub — Nova Benefits Assignment](https://github.com/Abhay-SKulkarni123/nova-benefits)
