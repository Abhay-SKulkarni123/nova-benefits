# Reviewed Questions and Approved Decisions

**Status:** Phase 0 human review decisions approved on 2026-12-02. U1–U11 are approved for Phase 1, with U9 as an administrative input, U10 as prototype-only, and U11 with a re-error sensitivity. No Phase 1 work has started.

This file records questions that were reviewed against the PDF. Questions answered directly by the source are listed as resolved. Remaining questions were rechecked, classified, and submitted for human review. The approved decisions are recorded below.

## Review method and classification

- The PDF was re-read (all 8 pages) to recheck the exact wording for each remaining question.
- No extraction error was found in `research/client-schedule.csv` or `research/operating-rules.md`; the extracted schedule data and operating-rule facts were not changed.
- On 2026-12-02, the human reviewer approved U1–U8 primary conventions, U9 with an administrative input, U10 for the prototype only, and U11 with a re-error sensitivity refinement.
- Classifications used:
  - **Explicitly answered by source:** the PDF directly states the answer.
  - **Reasonable modelling convention:** the PDF does not state the answer directly, but a natural, low-risk interpretation follows from the source. It is an approved convention, not an assignment requirement.
  - **Genuine source ambiguity:** the source is silent or the rules conflict; materially different interpretations are plausible. The approved primary convention is a modelling decision, not a source fact.

## Resolved during source review

| Former ID | Question | Resolution | Source |
|---|---|---|---|
| Q1 | Where is the original assignment PDF? | The PDF is at `reference/Nova-Benefits.pdf` (8 pages). The expected path `source/renewal-rush-45k-assignment.pdf` was empty. This is a file-path discrepancy, not an assignment ambiguity; the available PDF was used and not modified. | File check |
| Q2 | What exactly does “Renewal Rush 45K” require? | The full problem, objectives, model requirements, decisions, prototype scope, deliverables, and evaluation criteria are stated across the PDF. Documented in `problem-understanding.md` and `operating-rules.md`. | p1-8 |
| Q3 | Do the 25-client count and 45,000 total lives reconcile? | Yes. The extracted CSV contains 25 rows and sums to 45,000 lives; independently verified against the PDF. | p2-3 |
| Q4 | What does “expected arrival date” mean? | The schedule column is “Data expected,” and the workflow says client HR sends data to Nova on the date shown in the schedule. The CSV uses that date as `expected_data_date` in ISO format. Intra-day timing is U1. | p1-2 |
| Q5 | Is “insurer” the incumbent insurer or a prospective quoting insurer? | The schedule's Insurer column identifies the insurer to which Nova uploads clean records and which endorses them. The brief does not distinguish incumbent versus prospective insurer or require that distinction. | p2-4 |
| Q6 | What uniquely identifies a client if names are absent? | Client labels are present: “Client D” through “Client C.” The CSV uses the exact labels as `client_id`. | p2-3 |
| Q7 | What are the assignment's operating rules? | Extracted with page references in `operating-rules.md`. | p1-8 |
| Q8 | What is the definition of capacity and the required model outputs? | Capacity is 6 ops associates × 300 records validated/uploaded per associate per day. Part A specifies the daily model rows and the baseline, last-safe-day, and plan questions. | p3, p5 |
| Q9 | What must the employee-verification prototype verify, and against what source? | Part D specifies the prototype: employees check their own details and add dependents before HR sends data to Nova, with the listed musts and description requirements. | p7 |
| Q10 | What is the required submission format and deadline? | Email everything in one reply to hari_shankar@nova-benefits.com within 72 hours. The deliverables table specifies formats and limits. The exact clock start is U9. | p7-8 |

## Human review of remaining questions

### U1 — Data arrival and processing cutoff

- **Source:** p1: “Client HR sends employee data to Nova, on the date shown in the client schedule.” p3: “Records validated on a day are uploaded that day. Anything beyond the day's capacity carries over to the next working day.” The source gives a date, not a time of day or daily cutoff.
- **Classification:** Reasonable modelling convention. The same-day rule is explicit; the arrival time is not.
- **Approved primary convention:** Treat all data expected on date D as available at the start of D and eligible for validation/upload on D, subject to that day's capacity and FIFO. If D is not an ops working day, first processing is the next working day.
- **Consequences:** No artificial arrival delay; daily capacity is the only constraint. If data instead arrives after the day's processing cut-off, its validation shifts to the next working day, increasing backlog and the risk that late clients miss 1 April.
- **Retained alternative (not base):** Late-arrival convention: data expected on D is available at the start of the next working day. This is a material one-day shift for every client and remains documented, but is not the approved base case.
- **Status:** Approved — base case.

### U2 — One record equals one life

- **Source:** p1: “Together they cover 45,000 employees and dependents (‘lives’).” p1: “Every life must have an active e-card.” p2: “Nova's ops team validates each record and uploads clean records to the insurer.” p3: “Records validated and uploaded per associate per day 300.” p3: “Records that arrive with an error.” The source never explicitly states a 1:1 mapping between records and lives.
- **Classification:** Reasonable modelling convention.
- **Approved primary convention:** 1 record = 1 life = 1 e-card holder. Base demand is 45,000 records.
- **Consequences:** Capacity demand is 45,000 records. At 6 associates × 300 records/day = 1,800 records/day, pure validation capacity is 25 working days. Error counts and revalidation load are based on 45,000 records. If records and lives differ, both capacity demand and error-loop volume change.
- **Retained alternative (not base):** Parameterize `r = records per life`. If `r ≠ 1`, demand in records is `45,000 × r`; e-card issuance remains 45,000 lives. No numeric value of `r` is approved because the source gives no employee/dependent split.
- **Status:** Approved — base case.

### U3 — April 1 e-card deadline

- **Source:** p1: “Every life must have an active e-card (their health insurance ID) by 1 April. An employee hospitalised on 1 April without an e-card cannot use cashless treatment.” p4: “Upload to endorsement 4 calendar days”; “Endorsement to e-card 1 calendar day.”
- **Classification:** Reasonable modelling convention. The deadline is explicit; whether an e-card generated on 1 April itself satisfies it is not.
- **Approved primary convention:** Require the e-card to be generated on or before 31 March 2027, so it is active at the start of 1 April. With 4 calendar days to endorsement and 1 calendar day to e-card, the **base-case last safe upload is Friday 26 March 2027**.
- **Consequences:** An upload on 26 March endorses on 30 March and produces an e-card on 31 March. Uploads on 27 March or later cannot produce a compliant e-card by 1 April under this convention and are at risk of being counted as missed.
- **Retained alternative (not base):** Allow an e-card generated on 1 April to count as active “by 1 April.” The alternative last safe upload becomes Saturday 27 March 2027. **March 27 is retained as an alternative scenario, not the base case.**
- **Status:** Approved — base case is 26 March; 27 March alternative retained.

### U4 — Contractor productivity before automation

- **Source:** p3: “Records validated and uploaded per associate per day 300.” p4, contract associates: “Work at 50% productivity for their first 6 working days, then 100%.” p4: “₹1,800 per person per working day.” The ₹1,800 figure is a cost, not a record rate.
- **Classification:** Reasonable modelling convention.
- **Approved primary convention:** A contract associate at 100% handles 300 records per working day, the same as an ops associate. The first 6 working days are at 50% = 150 records/day; after that, 300 records/day. This applies before automation; the automation interaction is U5.
- **Consequences:** Each contractor adds 150 records/day during ramp and 300 records/day after ramp. Cost remains separate at ₹1,800 per person per working day.
- **Status:** Approved — base case.

### U5 — Automation productivity and contractor ramp-up

- **Source:** p4, automation: “Once live, every associate (permanent and contract) handles 450 records per day.” p4, contract associates: “Work at 50% productivity for their first 6 working days, then 100%.” The rules conflict for a contractor still in ramp after automation goes live.
- **Classification:** Genuine source ambiguity; approved primary convention.
- **Approved primary convention:** Automation sets the full-productivity base rate to 450 records/day. The contract ramp remains a multiplier: **225 records/day for a contractor during the six-working-day ramp, then 450 records/day thereafter**. Permanent associates handle 450 records/day once automation is live.
- **Consequences:** A new contractor is not immediately at 450 records/day; they add 225 records/day during ramp, then 450. If automation goes live before a contractor finishes ramp, total capacity is lower than under an absolute-450 reading.
- **Retained alternative (configurable, not base):** Automation overrides the ramp; every associate, including a new contractor, handles 450 records/day immediately once live. **The absolute-450 interpretation remains configurable but is not the base case.**
- **Status:** Approved — base case is 225/day during ramp, then 450/day; absolute-450 alternative configurable.

### U6 — Calendar versus working days for HR templates

- **Source:** p4: “If sent at least 7 days before that client's data date, the client's error rate drops from 15% to 6%.” The brief uses “calendar days” for insurer and correction timing, and “working days” for ops and automation, but leaves this lead time unqualified.
- **Classification:** Genuine source ambiguity; approved primary convention.
- **Approved primary convention:** 7 calendar days. The template must be sent on or before `data_date − 7 calendar days`; if that date is not a day the KAM can send, send earlier. Under this convention, the earliest eligible client is Client I (data date Monday 22 February 2027), with a send-by date of Monday 15 February 2027, the scenario start. Clients D–H have send-by dates before 15 February and are not eligible.
- **Consequences:** Eligibility begins with Client I. A client whose 7-day window begins before the 15 February takeover cannot receive the template in time.
- **Retained alternative (not base):** 7 working days (Monday–Saturday). The earliest eligible client would become Client J (data date Tuesday 23 February 2027), with a send-by date of Monday 15 February 2027. Client I would require a send date of Saturday 13 February 2027, before the scenario starts.
- **Status:** Approved — base case is 7 calendar days; 7-working-day alternative documented, not base.

### U7 — Automation build start, Sunday requests, and go-live

- **Source:** p4: “You can request it on any day. The build starts on your request date or Mon 1 Mar, whichever is later, and takes 10 working days (Mon–Sat).” The source does not state the exact go-live time or whether the start date counts as day 1.
- **Classification:** Reasonable modelling convention. Any-day requests and Monday–Saturday build days are explicit; the exact day-count and go-live timestamp are not.
- **Approved primary convention:**
  - Build start is `max(request date, Monday 1 March 2027)`.
  - If the build start is a working day (Monday–Saturday), it is build day 1. If the build start is a Sunday, build day 1 is the next Monday; Sunday is not a build day.
  - Count 10 working days, skipping Sundays. Automation is available at the start of the next working day after the 10th build day. This avoids same-day partial capacity.
- **Consequences:** A Sunday request does not accelerate the build relative to a Monday request. Example: request Sunday 7 March 2027 → build day 1 Monday 8 March → 10th build day Thursday 18 March → automation live Friday 19 March. A Monday 8 March request gives the same live date. A request before 1 March starts on 1 March → 10th build day Thursday 11 March → automation live Friday 12 March.
- **Retained alternative (not base):** Count the start date as day 0 and make automation available at the start of the 10th working day, one day earlier. Letting Sunday count as a build day would contradict “working days (Mon–Sat)” and is not approved.
- **Status:** Approved — base case; day-0 alternative documented, not base.

### U8 — Contractor payment through March 31

- **Source:** p4: “₹1,800 per person per working day, paid from their first productive day until 31 Mar.” Policies start 1 April 2027; 31 March 2027 is a Wednesday and an ops working day.
- **Classification:** Reasonable modelling convention. The pay period is explicit; inclusivity of 31 March is not stated in formal terms.
- **Approved primary convention:** Include 31 March as a paid working day. Pay each contractor for each working day from their first productive day through 31 March inclusive.
- **Consequences:** This adds one paid day per contractor compared with stopping on 30 March. At the maximum 10 contractors, the maximum difference is ₹18,000 (10 × ₹1,800), assuming all are productive on 31 March. Actual cost depends on hiring dates.
- **Retained alternative (not base):** Treat “until 31 Mar” as exclusive and pay through 30 March. This reduces the maximum budget by ₹18,000 but may not pay for a day actually worked.
- **Status:** Approved — base case includes 31 March; exclusive alternative documented, not base.

### U9 — 72-hour submission clock

- **Source:** p1: “This assignment takes 6 to 8 hours of focused work. Submit within 72 hours.” The source does not state when the clock starts.
- **Classification:** Genuine source ambiguity; approved primary convention. This is administrative and does not change the capacity model.
- **Approved administrative input:** The 72-hour deadline must be calculated from the **actual assignment email receipt timestamp**. Record that timestamp as a **configurable/manual input**. It affects submission timing, not the capacity model, and does not block capacity modelling.
- **Consequences:** This sets the actual submission deadline. Starting from the fictional scenario date (15 February 2027) would be nonsensical.
- **Status:** Approved — administrative input; configurable/manual; does not block capacity modelling.

### U10 — Employee verification CSV schema

- **Source:** p7: “Produce a clean, corrected file that HR can send to Nova.” p7: “Use dummy data only. Do not use any real person's information.” No schema is provided.
- **Classification:** Genuine source ambiguity; approved primary convention.
- **Approved prototype-only convention:** For the prototype only, use a documented dummy CSV with one row per covered person (employee or dependent) and fields: `member_id, employee_id, member_type, full_name, date_of_birth, relationship, verification_status`. This supports the brief's example errors (wrong date of birth, missing dependent, duplicate ID, misspelt name) and produces a clean file.
- **Important limitation:** This is a **prototype-only schema**. It is **not a confirmed Nova/insurer production schema** and is not an assignment requirement.
- **Consequences:** The prototype can be built and tested without inventing a production Nova schema. If Nova or HR supplies a required production schema, replace this one.
- **Status:** Approved — prototype only; not a confirmed production schema.

### U11 — Corrected-record quality guarantees

- **Source:** p4: “corrected record returns 3 calendar days later and must be validated again.” p4, missed error: “goes to client HR, returns 3 days later, and must be validated again.” The source does not state that corrected records are error-free.
- **Classification:** Reasonable modelling convention, with an approved sensitivity.
- **Approved base convention:** Corrected records return clean. They are revalidated but do not re-enter the initial-error process. Each caught or missed error creates at most one correction loop.
- **Approved re-error sensitivity (not base):** Returned records are subject to the applicable error rate and must go through another correction loop. The applicable rate is **15% normally**, or **6% if the client's HR template applied**. This sensitivity is not the base case.
- **Consequences:** In the base case, error loops are bounded and capacity is consumed by one revalidation per erroneous record. In the sensitivity, loops repeat and late-March capacity and misses can increase.
- **Status:** Approved — base clean return; re-error sensitivity approved, not base.

## Summary of approved decisions

| ID | Approved convention | Classification | Base / alternative status | Human decision |
|---|---|---|---|---|
| U1 | Data expected on D is available at start of D and processable that day, subject to capacity. | Reasonable convention | Base; late-arrival alternative not base. | Approved |
| U2 | 1 record = 1 life; base demand 45,000 records. | Reasonable convention | Base; records-per-life `r` alternative not base. | Approved |
| U3 | E-card generated by 31 March; last safe upload 26 March. | Reasonable convention | Base 26 March; 27 March alternative retained, not base. | Approved |
| U4 | Contract 100% = 300 records/day; 50% = 150/day for first 6 working days. | Reasonable convention | Base. | Approved |
| U5 | Automation base 450/day; contractor ramp 225/day for six working days, then 450/day. | Genuine ambiguity | Base 225/450; absolute-450 alternative configurable, not base. | Approved |
| U6 | HR template lead time is 7 calendar days. | Genuine ambiguity | Base 7 calendar days; 7-working-day alternative not base. | Approved |
| U7 | Build day 1 is first working day on/after start; 10 working days skipping Sundays; live next working day after day 10. | Reasonable convention | Base; day-0 alternative not base. | Approved |
| U8 | Contractor pay includes 31 March. | Reasonable convention | Base inclusive; exclusive alternative not base. | Approved |
| U9 | 72-hour clock starts at actual assignment email receipt timestamp; configurable/manual input. | Genuine ambiguity (administrative) | Does not block capacity modelling. | Approved |
| U10 | Prototype CSV: one row per covered person with member/employee ID, type, name, DOB, relationship, status. | Genuine ambiguity | Prototype only; not a confirmed Nova/insurer production schema. | Approved |
| U11 | Corrected records return clean; one correction loop per error. | Reasonable convention + sensitivity | Base clean; re-error sensitivity at applicable rate (15%, or 6% with template), not base. | Approved |

## Deferred Phase 1 implementation choices (not Phase 0 ambiguities)

The brief deliberately leaves these to the candidate. They are not resolved in Phase 0.

- Queue order other than FIFO (p3).
- Contract associate count and decision date (p6).
- HR-template client selection, up to five clients, and send dates (p6).
- Automation request and go-live date (p6).
- Tracker choice (p6).
- The “one number that matters most” in the five-sentence summary (p5).
- Plan B design and client-HR communication (p6).

## Source-path note

The user-stated path was `source/renewal-rush-45k-assignment.pdf`. The file present in the workspace is `reference/Nova-Benefits.pdf`. The PDF content and hash are recorded in `source/README.md` and `research/source-traceability.md`.
