# Operating Rules

**Source:** `reference/Nova-Benefits.pdf` (8 pages). Page references below refer to PDF pages.

This file records rules stated in the assignment. Where the source is silent or a modelling convention is needed, the approved U1–U11 decisions are recorded in `decisions/open-questions.md`, `decisions/decision-log.md`, and `research/assumptions.md`; they are not silently folded into the source rules below. Deferred Phase 1 implementation choices are listed in §15.

## 1. Ground rules and process constraints (p1)

- The assignment is expected to take **6 to 8 hours of focused work**.
- Submit **within 72 hours**.
- A perfect plan is not expected; the plan should survive the **last week of March**.
- Simplicity is explicitly favoured: “A simple model that is right beats a complex one that is impressive. A clear answer in five sentences beats ten slides.”
- AI use is allowed, but **sharing AI chat links is mandatory**. Submissions without them are not evaluated.
- **No insurance knowledge is needed**; everything needed is in the brief.
- If anything is unclear, the brief instructs the candidate to make an assumption, move on, and list every assumption in an “Assumptions” section. Assumptions are judged on reasonableness, not on matching Nova's own assumptions.
- **Numbers must reproduce.** Nova will open the model and change inputs. A model that only works with the given numbers fails.
- In the 45-minute call, Nova will change two inputs live and ask the candidate to update the model and plan on screen share, with AI if desired.

## 2. Scenario and deadline (p1)

- The scenario date is **Monday, 15 February 2027**.
- Nova has **25 corporate clients** whose group health policies start on **Thursday, 1 April 2027**.
- Together the clients cover **45,000 employees and dependents (“lives”)**.
- **Every life must have an active e-card by 1 April.**
- An employee hospitalised on 1 April without an e-card cannot use cashless treatment; this becomes an escalation from the client's HR to Nova's CEO.
- The candidate is taking over the renewal operation on 15 February 2027.
- The job in one line: **get as many of the 45,000 lives e-carded by 1 April as possible, and tell Nova honestly how many cannot be saved and what will be done about them.**

## 3. Workflow and turnarounds (p1-2, p4)

1. **Client HR sends employee data to Nova** on the date shown in the client schedule.
2. **Nova's ops team validates each record and uploads clean records** to the insurer.
3. **The insurer endorses the record** (adds it to the policy) **4 calendar days after upload**.
4. **The e-card is generated 1 calendar day after endorsement.**

The brief separately states the insurer timing as:

- **Upload to endorsement: 4 calendar days** (p4).
- **Endorsement to e-card: 1 calendar day** (p4).

The same-day rule and queue rules that govern step 2 are in section 5.

## 4. Client schedule (p2-3)

- **All 25 clients** are listed in the order their data arrives.
- The schedule must be copied into the model as the **starting input** (p2).
- The schedule columns are **Client**, **Lives**, **Data expected**, and **Insurer** (p2-3).
- The schedule total is **45,000 lives** (p3).
- The extracted CSV preserves the original client order, uses ISO dates (`YYYY-MM-DD`), and contains exactly four columns: `client_id`, `lives`, `expected_data_date`, `insurer`.
- The CSV was verified against a second extraction from the PDF with `research/verify_client_schedule.py`.

## 5. Capacity and queue rules (p3)

- **Ops associates today: 6.**
- **Records validated and uploaded per associate per day: 300.**
- **Ops working days: Monday to Saturday (Sunday off).**
- **Same-day rule:** records validated on a day are uploaded that day. Anything beyond the day's capacity carries over to the next working day.
- **Queue order:** first in, first out, unless a different order is explicitly chosen.

## 6. Data quality and error handling (p3-4)

- **15%** of records arrive with an error. Examples given: wrong date of birth, missing dependent, duplicate ID.
- Nova's validation catches **80% of erroneous records**.
- **What happens to a caught error:** it is sent back to client HR. The corrected record returns **3 calendar days later** and must be validated again.
- **What happens to a missed error:** it is uploaded, then rejected by the insurer on the endorsement date (**4 days after upload**). It goes to client HR, returns **3 days later**, and must be validated again.
- Revalidation consumes validation capacity again (the brief says the record “must be validated again”).

## 7. Insurer timing (p4)

- **Upload to endorsement: 4 calendar days.**
- **Endorsement to e-card: 1 calendar day.**

These are stated as **calendar days**, not working days.

## 8. Available levers (p4)

### 8.1 Contract associates

- **Productive 5 calendar days after the decision to hire.**
- Work at **50% productivity for their first 6 working days**, then **100%**.
- **Max 10** contract associates, described as “training capacity.”
- Cost: **₹1,800 per person per working day**, paid from their first productive day until **31 March**.
- The lever row does not explicitly state the 100%-productivity records-per-day baseline. U4 approved the base convention **100% = 300 records/day**; this is an approved assumption, not a source rule.

### 8.2 HR validation template

- The KAM sends the client a self-check template.
- If the template is sent **at least 7 days before that client's data date**, the client's error rate drops **from 15% to 6%**.
- **KAM bandwidth: max 5 clients in total.**
- The brief does not specify whether the 7-day lead time is calendar days or working days. U6 approved **7 calendar days** as the base convention; the 7-working-day interpretation is a documented non-base alternative.

### 8.3 Bulk validation automation

- The product team builds a validation script.
- The candidate can request it **on any day**.
- The build starts on the **request date or Monday, 1 March, whichever is later**.
- The build takes **10 working days (Monday–Saturday)**.
- Once live, **every associate (permanent and contract) handles 450 records per day**.
- The brief does not specify how the 450-record rate interacts with a contract associate's 50% ramp, nor the exact go-live convention after 10 working days. U5 approved the base automation rate **450/day** with the contractor ramp **225/day for six working days, then 450/day**; the absolute-450 interpretation is a configurable alternative, not base. U7 approved the timing convention: build day 1 is the first working day on/after start, 10 working days skipping Sundays, and automation live at the start of the next working day after day 10. These are approved assumptions, not source rules.

## 9. Capacity model requirements (Part A) (p5)

- Build a **day-by-day model** in **Excel or Google Sheets** from **15 February to 1 April**.
- All inputs — **capacity, error rates, TATs, and lever settings** — must sit in **one input block**, so that changing any input updates the model.
- Keep **all formulas live**.
- **One input tab and one daily calculation tab is enough**; build the simplest model that answers the questions.
- For each day, the model must show:
  1. New records arriving, and corrected records returning from HR.
  2. Validation capacity available, and records processed.
  3. Backlog carried forward.
  4. Records uploaded, endorsed, and e-carded.
  5. Cumulative lives with an e-card.
- The model must answer:
  - **Baseline:** with no levers used, how many lives will not have an e-card on 1 April?
  - **The last safe day:** what is the last date a record can be uploaded and still get an e-card by 1 April? What is the last date a record can arrive with an error and still make it?
  - **Your plan:** with the chosen levers, how many lives miss? If the answer is not zero, explain why zero is not reachable.

## 10. Decisions and Plan B (Part C) (p6-7)

- Provide **three decisions with exact dates**. “Early March” is not an answer.
- Each decision must include the exact date and the numbers from the model that prove it is the right call at that point.
- The three decisions are:
  1. **Contract hiring:** how many associates, and on what date is the decision made? What happens to the plan if the decision is made 5 days later?
  2. **HR validation template:** which clients get it (max 5), and by what date must each one be sent? Why those clients?
  3. **Automation:** whether to ask the product team to build it. If yes, when does it go live, and what is it worth in lives saved compared with hiring?
- **Plan B:** some lives may still miss 1 April. State what will be done for them, what will be told to client HR, and when.
- **Budget:** state the plan's contract-staffing cost, whether it is worth it, and justify it in one paragraph.
- **Where you disagreed with AI:** name one recommendation an AI tool gave that was rejected, and why.

## 11. Optional tracker (Part B) (p6)

- Part B is **optional** and earns **up to 10 bonus points**. Skipping it costs nothing.
- Complete Parts A, C, and D first.
- Pick one tracker, state in one line why it was chosen, and design it as a working sheet or mockup.
- A tracker is only useful if it changes what someone does that day.
- For the tracker, show:
  - The **5 to 8 metrics** it tracks, and where each number comes from.
  - The **thresholds (green, amber, red)** and the action each one triggers.
  - **Who looks at it, and when in the day.**
- Tracker options:
  - **Client data tracker** — owner: KAM team. Must answer: which clients are at risk of sending data late or with errors? When does the KAM escalate, and to whom?
  - **Pipeline ageing tracker** — owner: Ops team. Must answer: how many records sit at each stage, and for how many days? What backlog level triggers extra hiring or weekend shifts?
  - **Rejection velocity tracker** — owner: Quality team. Must answer: if insurer rejections spike for one client or insurer, how does the plan adjust automatically?

## 12. Employee verification tool (Part D) (p7)

- Most of the 15% data errors come from the employee's own details: wrong date of birth, a spouse or child not added, a misspelt name. HR forwards a spreadsheet and nobody checks it; formal emails asking employees to “verify your details” get ignored.
- Build a **rough working prototype** of a tool that gets employees to check their own details and add dependents **before HR sends the data to Nova**.
- The prototype can be a WhatsApp flow, a one-page web app, a micro-dashboard, or anything else buildable with AI.
- Spend **no more than 90 minutes** on it. A working idea is required, not a finished product.
- It must:
  - Feel like something an employee would actually open, not a corporate form.
  - Use social proof or peer pressure, such as “78% of your team has verified” or a team leaderboard for HR.
  - Produce a clean, corrected file that HR can send to Nova.
  - Work on a phone.
  - Use **dummy data only**. Do not use any real person's information.
- In under one page, describe:
  - **The hook:** why an employee opens it within 24 hours.
  - **The social reward:** what makes them finish and nudge colleagues.
  - **The guardrail:** what the tool must never do, considering health information and privacy.
  - **The impact:** the estimate of how much it cuts the 15% error rate, and how that would be measured in a pilot.

## 13. Submission requirements (p7-8)

- Email everything in **one reply** to **hari_shankar@nova-benefits.com** within **72 hours**.
- Required and optional deliverables:

| Deliverable | Format | Required? |
|---|---|---|
| 5-sentence summary | Page one of the document | Yes |
| Capacity model (Part A) | Excel or Google Sheet, formulas live, editable inputs | Yes |
| Decisions and Plan B (Part C) | Max 3 pages or 6 slides | Yes |
| Tool prototype (Part D) | Working link or file, plus the one-page description | Yes |
| Assumptions | A short list in the document | Yes |
| AI chat links | For all parts | Yes |
| Tracker (Part B) | Sheet or mockup | Optional, bonus |

## 14. Evaluation criteria (p8)

Listed in order of importance, most important first:

1. **Simplification:** Do the five sentences tell the problem, the answer, and the ask? Is the model the simplest one that works?
2. **Mathematical integrity:** Does the model look ahead? Does it account for corrected records coming back? Does it survive when an input is changed?
3. **Judgment:** Are the decisions dated and backed by numbers? Is Plan B honest about what cannot be saved?
4. **Building with AI:** Does the tool work? Would an employee actually use it? Did the candidate check AI's work?
5. **Communication:** Could the Head of Operations act on the submission without a call?
6. **Bonus — operational empathy:** If a tracker was built, does it help the person who uses it, or just report numbers?

The brief also states: “Polish matters least. A plain sheet and a plain document with clear thinking will beat a designed deck with vague answers.”

## 15. Approved conventions, alternatives, sensitivities, and deferred Phase 1 choices

### 15.1 Approved base cases (not source facts)

U1–U11 are approved base conventions for Phase 1. They cover modelling conventions, an administrative input, and prototype scope. They are recorded in `decisions/open-questions.md`, `decisions/decision-log.md`, and `research/assumptions.md`. None of these is an unresolved Phase 0 assumption.

### 15.2 Approved configurable alternatives and sensitivity scenarios (not base)

- **U3 — 27 March alternative:** allow an e-card generated on 1 April; the alternative last safe upload is 27 March 2027. Base remains 26 March.
- **U5 — absolute-450 alternative:** every associate handles 450 records/day immediately after automation go-live. Base remains 225/day during the contractor's six-working-day ramp, then 450/day.
- **U11 — re-error sensitivity:** returned records are subject to the applicable error rate (15%, or 6% with the HR template) and go through another correction loop. Base remains a clean return with at most one correction loop.

Other documented non-base interpretations remain in `decisions/open-questions.md` for reference but are not approved as base cases or formal sensitivity scenarios.

### 15.3 Genuinely open Phase 1 implementation choices (not Phase 0 ambiguities)

The brief deliberately leaves these choices to the candidate; they are not unresolved Phase 0 assumptions:

- Queue order other than FIFO (p3).
- Contract associate count and decision date (p6).
- HR-template client selection and send dates (p6).
- Automation request and go-live date (p6).
- Tracker choice (p6).
- The “one number that matters most” in the five-sentence summary (p5).
- Plan B design (p6).
