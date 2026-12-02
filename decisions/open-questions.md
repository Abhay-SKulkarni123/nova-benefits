# Reviewed Questions and Approved Decisions

**Status:** Phase 0 human-review decisions U1–U11 were approved on 2026-12-02. Phase 1 implementation and validation are complete. Phase 2 model-backed recommendations are recorded in `decisions/phase-2-decision-log.md`. The source-review questions and approved conventions below are retained for traceability.

This file records questions reviewed against the assignment PDF. Questions answered directly by the source are listed as resolved. Remaining questions were classified and submitted for human review. The approved decisions are recorded below. Phase 2 choices are recommendations based on the validated model; they do not change the source facts or approved Phase 0 conventions.

## Review method and classification

- The assignment PDF was reviewed across all 8 pages.
- The extracted client schedule and operating rules were checked against the source; the extracted schedule data and operating-rule facts were not changed.
- On 2026-12-02, the human reviewer approved U1–U8 primary conventions, U9 with an administrative input, U10 for the prototype only, and U11 with a re-error sensitivity refinement.
- Classifications used:
  - **Explicitly answered by source:** the PDF directly states the answer.
  - **Reasonable modelling convention:** the PDF does not state the answer directly, but a natural, low-risk interpretation follows from the source. It is an approved convention, not an assignment requirement.
  - **Genuine source ambiguity:** the source is silent or the rules conflict; materially different interpretations are plausible. The approved primary convention is a modelling decision, not a source fact.

## Resolved during source review

| Former ID | Question | Resolution | Source |
|---|---|---|---|
| Q1 | Where is the original assignment PDF? | The PDF is at `reference/Nova-Benefits.pdf` (8 pages). The expected path `source/renewal-rush-45k-assignment.pdf` was empty. This is a file-path discrepancy, not an assignment ambiguity; the available PDF was used and not modified. | File check |
| Q2 | What exactly does “Renewal Rush 45K” require? | The full problem, objectives, model requirements, decisions, prototype scope, deliverables, and evaluation criteria are documented in the research files and submission materials. | p1–8 |
| Q3 | Do the 25-client count and 45,000 total lives reconcile? | Yes. The extracted schedule contains 25 clients and sums to 45,000 lives. | p2–3 |
| Q4 | What does “expected arrival date” mean? | The schedule column is “Data expected,” and the workflow says client HR sends employee data to Nova on the date shown. Intra-day timing is U1. | p1–2 |
| Q5 | Is “insurer” the incumbent insurer or a prospective quoting insurer? | The schedule's Insurer column identifies the insurer to which Nova uploads clean records and which endorses them. The brief does not require a distinction between incumbent and prospective insurer. | p2–4 |
| Q6 | What uniquely identifies a client if names are absent? | Client labels are present (“Client A” etc.); the extracted schedule uses those exact labels as `client_id`. | p2–3 |
| Q7 | What are the assignment's operating rules? | Extracted with page references in `research/operating-rules.md`. | p1–8 |
| Q8 | What is the definition of capacity and the required model outputs? | Capacity is 6 ops associates × 300 records validated/uploaded per associate per day. Part A specifies daily model rows and baseline, last-safe-day, and plan questions. | p3, p5 |
| Q9 | What must the employee-verification prototype verify, and against what source? | Part D specifies that employees check their own details and add dependents before HR sends data to Nova, with the listed must-haves and explanation requirements. | p7 |
| Q10 | What is the required submission format and deadline? | Submit all materials in one reply within 72 hours. The exact clock start is U9. | p7–8 |

## Human review of remaining questions — approved U1–U11

### U1 — Data arrival and processing cutoff

- **Source:** The brief says client HR sends data on the date shown in the schedule and that records validated on a day are uploaded that day; excess carries to the next working day. It gives no time-of-day cutoff.
- **Classification:** Reasonable modelling convention.
- **Approved base:** Data expected on date D is available at the start of D and can be processed on D, subject to capacity and FIFO. If D is not a working day, processing begins on the next working day.
- **Alternative, not base:** Data is available only at the start of the next working day.

### U2 — One record equals one life

- **Source:** The brief states 45,000 employees and dependents (“lives”), that every life needs an e-card, and that Nova validates records. It does not explicitly state a 1:1 mapping.
- **Classification:** Reasonable modelling convention.
- **Approved base:** 1 record = 1 life = 1 e-card holder; demand is 45,000 records.
- **Alternative, not base:** Parameterize `r = records per life`; record demand becomes `45,000 × r`. No other value is approved.

### U3 — 1 April e-card deadline

- **Source:** Every life must have an active e-card by 1 April. Insurer upload-to-endorsement takes 4 calendar days and endorsement-to-e-card takes 1 calendar day.
- **Classification:** Reasonable modelling convention.
- **Approved base:** E-card generated by 31 March, so the last safe upload is 26 March (upload 26 March → endorsement 30 March → e-card 31 March).
- **Alternative, not base:** If an e-card generated on 1 April is accepted, the last safe upload is 27 March.

### U4 — Contractor productivity before automation

- **Source:** Standard associate capacity is 300 records/day; contractors work at 50% for their first 6 working days, then 100%.
- **Classification:** Reasonable modelling convention.
- **Approved base:** Contractor capacity is 150 records/day during the first 6 working days, then 300/day. ₹1,800 per working day is a separate cost input.

### U5 — Automation productivity and contractor ramp

- **Source:** Automation raises every associate to 450 records/day, while contractors ramp at 50% for their first 6 working days. The brief does not resolve the interaction.
- **Classification:** Genuine source ambiguity.
- **Approved base:** Automation sets full productivity to 450/day; a contractor in ramp is at 225/day, then 450/day after ramp.
- **Alternative, configurable but not base:** Automation overrides the ramp and immediately sets every associate to 450/day.

### U6 — Calendar versus working days for HR templates

- **Source:** The error-rate reduction applies if the template is sent at least 7 days before the client's data date; the unit is not specified.
- **Classification:** Genuine source ambiguity.
- **Approved base:** 7 calendar days. Send on or before `data_date − 7 calendar days`. Client I is the earliest eligible client under this convention.
- **Alternative, not base:** 7 working days (Monday–Saturday); Client J becomes the earliest eligible client.

### U7 — Automation build start and go-live

- **Source:** Build starts on request date or 1 March, whichever is later, and takes 10 working days (Monday–Saturday). Exact day-count convention and go-live time are unspecified.
- **Classification:** Reasonable modelling convention.
- **Approved base:** Build starts on `max(request date, 1 March 2027)`; day 1 is the first working day on or after that date; count 10 working days skipping Sundays; go-live is the next working day after day 10.
- **Alternative, not base:** Treat the start date as day 0 and make automation available one working day earlier.

### U8 — Contractor payment through 31 March

- **Source:** Contractors are paid ₹1,800 per person per working day from first productive day until 31 March.
- **Classification:** Reasonable modelling convention.
- **Approved base:** Include 31 March as a paid working day.
- **Alternative, not base:** Treat 31 March as exclusive; this can reduce cost by up to ₹18,000 for 10 contractors.

### U9 — 72-hour submission clock

- **Source:** The assignment says submit within 72 hours but does not state when the clock starts.
- **Classification:** Genuine source ambiguity; administrative.
- **Approved input:** Calculate from the actual assignment email receipt timestamp, entered as a configurable/manual input. It does not affect capacity modelling.

### U10 — Employee verification CSV schema

- **Source:** The brief requires a clean corrected file and dummy data but gives no schema.
- **Classification:** Genuine source ambiguity.
- **Approved prototype-only schema:** One row per covered person with `member_id, employee_id, member_type, full_name, date_of_birth, relationship, verification_status`.
- **Limitation:** This is not a confirmed Nova/insurer production schema.

### U11 — Corrected-record quality

- **Source:** Corrected records return after 3 calendar days and must be revalidated; the brief does not say they are error-free.
- **Classification:** Reasonable modelling convention with sensitivity.
- **Approved base:** Corrected records return clean; each erroneous record creates at most one correction loop.
- **Sensitivity, not base:** Returned records can re-error at the applicable rate: 15% normally or 6% where the HR template applied.

## Phase 1 implementation choices — resolved in Phase 2

The following choices were candidate-controlled in the brief and have now been resolved as model-backed recommendations. See `decisions/phase-2-decision-log.md` for scenario results and rationale.

- **Contractor count and decision date:** recommend 8 contractors; decision by 6 March 2027; first productive day 11 March.
- **HR-template selection:** recommend Clients A, B, C, R and W; latest send dates are R 25 February, W 4 March, A 11 March, B 13 March, and C 15 March 2027.
- **Automation:** request on 15 February; build starts 1 March; day 10 is 11 March; go-live is 12 March.
- **Tracker:** optional command-centre tracker remains a separate deliverable choice.
- **Five-sentence CEO summary:** lead with the 31 March coverage result and the remaining 180-life exposure.
- **Plan B:** targeted second-pass pre-upload QA for Clients B and C, with same-day HR correction requests. This is an operational proposal, not a quantified model lever or a guarantee.

## Source-path note

The assignment PDF is at `reference/Nova-Benefits.pdf`. The previously expected path `source/renewal-rush-45k-assignment.pdf` was not populated. The PDF content and hash are recorded in `source/README.md` and `research/source-traceability.md`.
