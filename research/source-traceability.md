# Source Traceability

## Source verification summary

| Item | Value |
|---|---|
| Source file | `reference/Nova-Benefits.pdf` |
| Expected file path | `source/renewal-rush-45k-assignment.pdf` — not present at review time |
| Page count | 8 |
| SHA-256 | `8808bd21c003e3ffa2ff861f1484227c702fc359485ddfeb982c25552e5a9c6e` |
| Embedded raster images | None detected; the pages contain vector text/tables |
| Footnotes / endnotes | None detected; each page has a page-number footer only |
| Text extraction methods | `pdftotext -raw`, `pdftotext -table`, `pypdf` |
| Independent schedule verification | `python research/verify_client_schedule.py` — **PASS** |
| Verified client rows | 25 |
| Verified total lives | 45,000 |
| Verified CSV/PDF match | Client order, lives, ISO dates, and insurer labels all match |

The PDF was not modified. The expected `source/` path was empty; the available PDF in `reference/` was used as the source of truth and the path discrepancy is recorded in `source/README.md`.

## Requirement traceability

Facts in this table are extracted from the assignment PDF. Approved modelling conventions are **not** source facts; they are recorded separately in the next section and in `research/assumptions.md`.

| ID | Assignment requirement or fact | PDF page | Documented in | Status |
|---|---|---|---|---|
| TR-01 | Assignment title and context: “Renewal Rush 45K” | p1 | `README.md`, `research/problem-understanding.md` | Confirmed |
| TR-02 | 6-8 hours of focused work; submit within 72 hours | p1 | `research/operating-rules.md`, `README.md` | Confirmed; U9 approved (actual assignment email receipt timestamp; configurable/manual input) |
| TR-03 | No perfect plan; plan must survive the last week of March; simplicity preferred | p1 | `research/problem-understanding.md`, `research/operating-rules.md` | Confirmed |
| TR-04 | AI allowed; AI chat links mandatory; submissions without links not evaluated | p1 | `README.md`, `research/operating-rules.md` | Confirmed |
| TR-05 | No insurance knowledge needed; everything needed is in the brief | p1 | `research/operating-rules.md` | Confirmed |
| TR-06 | Make an assumption if unclear, move on, and list every assumption in the submission | p1 | `research/assumptions.md`, `decisions/open-questions.md` | Confirmed; approved assumptions recorded in `research/assumptions.md` |
| TR-07 | Numbers must reproduce; model opened and inputs changed; model must survive | p1 | `research/operating-rules.md`, `README.md` | Confirmed |
| TR-08 | 45-minute live call; change two inputs and update model/plan on screen share | p1 | `research/operating-rules.md` | Confirmed |
| TR-09 | Monday 15 Feb 2027; 25 clients; policies start Thursday 1 Apr 2027; 45,000 lives | p1 | `research/problem-understanding.md`, `research/operating-rules.md` | Confirmed |
| TR-10 | Every life active e-card by 1 Apr; hospitalisation without e-card escalates to CEO | p1 | `research/problem-understanding.md`, `research/operating-rules.md` | Confirmed; U3 approved (base: e-card by 31 Mar, last safe upload 26 Mar; 27 Mar alternative) |
| TR-11 | Job in one line: maximise e-carded lives and honestly state what cannot be saved | p1 | `research/problem-understanding.md` | Confirmed |
| TR-12 | Workflow: HR sends data; Nova validates/uploads; insurer endorses after 4 calendar days; e-card after 1 calendar day | p1-2 | `research/problem-understanding.md`, `research/operating-rules.md` | Confirmed |
| TR-13 | Client schedule: 25 clients in data-arrival order; columns Client/Lives/Data expected/Insurer; total 45,000 | p2-3 | `research/client-schedule.csv`, `research/operating-rules.md` | Confirmed; verified by script; U2 base 1 record = 1 life |
| TR-14 | 6 ops associates; 300 records validated and uploaded per associate per day | p3 | `research/operating-rules.md`, `research/calculations.md` | Confirmed |
| TR-15 | Ops working days Monday to Saturday; Sunday off | p3 | `research/operating-rules.md` | Confirmed |
| TR-16 | Same-day rule; excess carries to next working day | p3 | `research/operating-rules.md` | Confirmed |
| TR-17 | Queue order FIFO unless a different order is chosen | p3 | `research/operating-rules.md`, `decisions/open-questions.md` | Confirmed; decision deferred |
| TR-18 | 15% of records arrive with an error; Nova catches 80% of erroneous records | p3 | `research/operating-rules.md`, `research/calculations.md` | Confirmed; U2 base 1 record = 1 life |
| TR-19 | Caught error sent back; corrected record returns 3 calendar days later; must be validated again | p4 | `research/operating-rules.md` | Confirmed; U11 base clean return; re-error sensitivity approved |
| TR-20 | Missed error rejected at endorsement (4 days after upload); returns 3 days later; must be validated again | p4 | `research/operating-rules.md` | Confirmed; U11 base clean return; re-error sensitivity approved |
| TR-21 | Upload to endorsement 4 calendar days; endorsement to e-card 1 calendar day | p4 | `research/operating-rules.md`, `research/calculations.md` | Confirmed |
| TR-22 | Contract associates: productive 5 calendar days after decision; 50% first 6 working days; then 100%; max 10; ₹1,800 per person per working day paid from first productive day until 31 Mar | p4 | `research/operating-rules.md`, `research/calculations.md` | Confirmed; U4 approved (100% = 300/day); U8 approved (pay includes 31 Mar) |
| TR-23 | HR validation template: KAM sends self-check; if sent at least 7 days before data date, error rate 15% to 6%; max 5 clients total | p4 | `research/operating-rules.md` | Confirmed; U6 approved (7 calendar days) |
| TR-24 | Bulk validation automation: request any day; build starts request date or Mon 1 Mar, whichever later; 10 working days Mon-Sat; once live every associate handles 450 records/day | p4 | `research/operating-rules.md`, `research/calculations.md` | Confirmed; U5 approved (225/day ramp, then 450/day); U7 approved timing convention; alternatives configurable |
| TR-25 | Clients A, B, C pay about ₹1.2 crore/year brokerage; client turned away unlikely to renew | p5 | `research/problem-understanding.md` | Confirmed |
| TR-26 | Mandatory five-sentence summary on page one; exactly five sentences; no jargon; specified five contents | p5 | `README.md`, `research/problem-understanding.md`, `research/operating-rules.md` | Confirmed |
| TR-27 | Part A: day-by-day Excel/Google Sheets model 15 Feb-1 Apr; one input block; live formulas; listed daily rows; baseline/last-safe-day/plan questions | p5 | `research/problem-understanding.md`, `research/operating-rules.md`, `research/calculations.md` | Confirmed; model not built in Phase 0 |
| TR-28 | Part B optional tracker (+10 bonus); pick one; 5-8 metrics; green/amber/red thresholds; owner and review time | p6 | `README.md`, `research/operating-rules.md` | Confirmed optional |
| TR-29 | Part C: three decisions with exact dates and model numbers; contract hiring; HR template; automation; Plan B; budget; AI disagreement | p6-7 | `README.md`, `research/problem-understanding.md`, `research/operating-rules.md` | Confirmed; decisions deferred |
| TR-30 | Part D: working employee-verification prototype; employee checks details/adds dependents; social proof; clean corrected file; phone; dummy data; under one-page description | p7 | `README.md`, `research/problem-understanding.md`, `research/operating-rules.md` | Confirmed; U10 approved for prototype only; not a production schema |
| TR-31 | Submit one email reply to hari_shankar@nova-benefits.com within 72 hours | p7 | `README.md`, `research/operating-rules.md` | Confirmed; U9 approved (actual assignment email receipt timestamp) |
| TR-32 | Deliverables table: summary, capacity model, decisions/Plan B, prototype, assumptions, AI links, optional tracker | p7-8 | `README.md`, `research/operating-rules.md` | Confirmed |
| TR-33 | Evaluation order and questions: simplification, mathematical integrity, judgment, building with AI, communication, bonus operational empathy | p8 | `research/problem-understanding.md`, `research/operating-rules.md` | Confirmed |
| TR-34 | Source availability | n/a | `source/README.md`, this file | Resolved with path discrepancy |
| TR-35 | Independent extraction verification | p2-3 | `research/verify_client_schedule.py`, this file | Confirmed: PASS |

## Deliverable matrix

| Deliverable | PDF page | Format or limit | Required? | Documented in |
|---|---|---|---|---|
| Five-sentence summary | p5, p7 | Page one; exactly five sentences; no jargon | Mandatory | `README.md`, `research/problem-understanding.md`, `research/operating-rules.md` |
| Capacity model (Part A) | p5, p7-8 | Excel or Google Sheet; live formulas; editable inputs | Mandatory | `README.md`, `research/operating-rules.md` |
| Decisions and Plan B (Part C) | p6-7 | Max 3 pages or 6 slides | Mandatory | `README.md`, `research/operating-rules.md` |
| Employee verification tool (Part D) | p7 | Working link or file, plus one-page description | Mandatory | `README.md`, `research/operating-rules.md` |
| Assumptions | p1, p7-8 | Short list in the submission document | Mandatory | `research/assumptions.md`, `README.md` |
| AI chat links | p1, p7-8 | For all parts | Mandatory | `README.md`, `research/operating-rules.md` |
| Tracker (Part B) | p6, p8 | Sheet or mockup | Optional, bonus (+10 points) | `README.md`, `research/operating-rules.md` |

## Approved assumption traceability (not source facts)

Approved on 2026-12-02. These are decisions about how to model the assignment where the source is silent or where a convention is needed. They are not requirements stated by the PDF. The full records are in `decisions/open-questions.md`, `decisions/decision-log.md`, and `research/assumptions.md`.

| ID | Approved base convention | Classification | Affected requirements |
|---|---|---|---|
| U1 | Data expected on date D is available at the start of D and processable that day, subject to capacity. Late-arrival alternative is not base. | Reasonable convention | TR-12, TR-16 |
| U2 | 1 record = 1 life; base demand is 45,000 records. Records-per-life `r` alternative is not base. | Reasonable convention | TR-13, TR-18 |
| U3 | E-card must be generated by 31 March 2027; base-case last safe upload is 26 March 2027. 27 March alternative is not base. | Reasonable convention | TR-10, TR-12 |
| U4 | Contract associate at 100% handles 300 records/day; 50% = 150/day for the first 6 working days. | Reasonable convention | TR-22 |
| U5 | Automation base is 450/day; contractor ramp is 225/day for six working days, then 450/day. Absolute-450 alternative is configurable, not base. | Genuine ambiguity | TR-24 |
| U6 | HR template lead time is 7 calendar days. 7-working-day alternative is not base. | Genuine ambiguity | TR-23 |
| U7 | Build starts on `max(request date, 1 March 2027)`; build day 1 is the first working day on/after start; 10 working days skipping Sundays; live at the start of the next working day after day 10. | Reasonable convention | TR-24 |
| U8 | Contractor pay includes 31 March 2027. Exclusive alternative is not base. | Reasonable convention | TR-22 |
| U9 | 72-hour deadline starts at the actual assignment email receipt timestamp; configurable/manual administrative input, not a capacity-model input. | Genuine ambiguity (administrative) | TR-02, TR-31 |
| U10 | Prototype CSV uses one row per covered person with the approved fields; prototype only, not a confirmed Nova/insurer production schema. | Genuine ambiguity | TR-30 |
| U11 | Corrected records return clean; each error creates at most one correction loop. Re-error sensitivity at the applicable rate (15%, or 6% with template) is not base. | Reasonable convention + sensitivity | TR-19, TR-20 |

All Phase 0 review questions have approved decisions; no Phase 0 question remains undecided. Deferred Phase 1 implementation choices are listed in `decisions/open-questions.md`.
