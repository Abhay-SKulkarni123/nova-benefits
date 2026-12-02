# Nova Benefits — Renewal Rush 45K

## Purpose

This repository is the working workspace for the Nova Benefits Founder's Office assignment titled **Renewal Rush 45K**.

The work is structured to keep source requirements, operating rules, assumptions, calculations, decisions, the capacity model, the employee-verification prototype, and the final submission separate.

## Status

**Phase 0 complete. Phase 1 has not started.**

- The original assignment was reviewed from `reference/Nova-Benefits.pdf` (8 pages).
- Phase 0 human review was completed on 2026-12-02. Decisions U1–U11 are approved and recorded in `decisions/`.
- The expected path `source/renewal-rush-45k-assignment.pdf` was not present at review time. The available PDF in `reference/` was treated as the source of truth; the PDF was not modified.
- All 25 clients were extracted to `research/client-schedule.csv`.
- Independent extraction verification passed: 25 client rows and 45,000 total lives.
- Operating rules, calculations, assumptions, open questions, and source traceability have been documented.
- No Excel model, capacity simulation, hiring recommendation, HR-template client selection, automation recommendation, or optimized plan has been produced.
- Phase 1 remains paused pending explicit go-ahead.

## Source material

The original assignment PDF is retained locally at `reference/Nova-Benefits.pdf` and is intentionally **not included in this public repository**. The `reference/*.pdf` rule in `.gitignore` excludes it from Git.

- 8 pages
- SHA-256: `8808bd21c003e3ffa2ff861f1484227c702fc359485ddfeb982c25552e5a9c6e`

The expected source path was empty at review time:

```text
source/renewal-rush-45k-assignment.pdf
```

See `source/README.md` for the source-path note.

## What the assignment requires

- Nova has **25 corporate clients** covering **45,000 employees and dependents (“lives”)**.
- The scenario date is **Monday, 15 February 2027**. Policies start **Thursday, 1 April 2027**.
- Every life must have an active e-card by **1 April 2027**.
- Client HR sends data on the date shown in the schedule.
- Nova validates and uploads clean records. The insurer endorses **4 calendar days** after upload; the e-card is generated **1 calendar day** after endorsement.
- Nova has **6 ops associates** today, each validating and uploading **300 records per day**, working **Monday to Saturday** (Sunday off).
- **15%** of arriving records contain an error. Nova catches **80%** of erroneous records. Caught records return after **3 calendar days** and must be validated again. Missed errors are rejected at endorsement, return after **3 calendar days**, and must be validated again.
- Available levers: contract associates, HR validation template, and bulk validation automation. Their exact limits and conditions are in `research/operating-rules.md`.
- The assignment asks for a simple, live-formula capacity model, three dated decisions, a Plan B, an employee-verification prototype, a five-sentence summary, an assumptions section, and AI chat links.

## Deliverables

| Deliverable | Format / limit | Required? | Source |
|---|---|---|---|
| 5-sentence summary | Page one of the submission, exactly five sentences, no jargon | Yes | p5, p7 |
| Capacity model (Part A) | Excel or Google Sheet, live formulas, editable inputs | Yes | p5, p7-8 |
| Decisions and Plan B (Part C) | Max 3 pages or 6 slides | Yes | p6-7 |
| Tool prototype (Part D) | Working link or file, plus a one-page description | Yes | p7 |
| Assumptions | Short list in the submission document | Yes | p1, p7-8 |
| AI chat links | For all parts | Yes | p1, p7-8 |
| Tracker (Part B) | Sheet or mockup | Optional, bonus (+10 points) | p6, p8 |

Submission: email everything in one reply to **hari_shankar@nova-benefits.com** within **72 hours** (p7).

## Directory structure

```text
Nova/
├── .gitignore
├── README.md
├── reference/
│   └── Nova-Benefits.pdf          # local only; not committed
├── source/
│   └── README.md
├── research/
│   ├── problem-understanding.md
│   ├── operating-rules.md
│   ├── assumptions.md
│   ├── calculations.md
│   ├── client-schedule.csv
│   ├── source-traceability.md
│   └── verify_client_schedule.py
├── capacity-model/
│   └── validation/
│       └── .gitkeep
├── employee-verification/
│   └── .gitkeep
├── decisions/
│   ├── open-questions.md
│   └── decision-log.md
└── submission/
    └── .gitkeep
```

## Phase 0 checks

- **Client count:** 25 rows in `research/client-schedule.csv`.
- **Total lives:** 45,000.
- **CSV columns:** `client_id`, `lives`, `expected_data_date`, `insurer`; all populated.
- **Source match:** client order, lives, ISO dates, and insurer labels match a second extraction from the PDF.
- **Operating rules:** documented with PDF page references in `research/operating-rules.md`.
- **Deliverables:** mandatory and optional deliverables identified in this README, `research/operating-rules.md`, and `research/source-traceability.md`.
- **Submission requirements:** email recipient, 72-hour window, formats, and limits documented.
- **Approved decisions:** U1–U11 are approved in `decisions/open-questions.md`, `decisions/decision-log.md`, and `research/assumptions.md`.

## Verification

Run the independent schedule check from the repository root:

```bash
python research/verify_client_schedule.py
```

Requires Python 3 and `pypdf`:

```bash
python -m pip install pypdf
```

Expected result: **PASS**, with 25 schedule rows and 45,000 total lives.

## Working rules

1. Source first: do not add requirements, rules, or numbers that are not supported by the source PDF.
2. Keep assignment operating rules in `research/operating-rules.md`, separate from `research/assumptions.md`.
3. Record every unresolved ambiguity in `decisions/open-questions.md` before making a decision.
4. Phase 0 is approved; do not start Phase 1 until the human reviewer gives explicit go-ahead.
5. Do not treat calculations as a baseline or optimized outcome; none have been produced.

## Review gate

**Phase 0 is complete and U1–U11 are approved. Phase 1 remains paused until explicit human go-ahead.**
