# Part C — Decisions and Plan B

## Objective and operating assumptions

The objective is to maximize the number of active e-cards by 31 March 2027, so coverage can begin on 1 April. Operations work Monday–Saturday; Sunday has no processing capacity. Under approved convention U1, data expected on a date is available at the start of that date and can be processed that day, subject to capacity. Under U2, one record represents one covered life. Records follow the stated FIFO queue unless an operational priority is explicitly applied. Correction and insurer turnaround times are calendar days.

## Decision 1 — Contract hiring

**Recommendation: approve eight contractors by 6 March 2027.** With the five-calendar-day hiring lead time, they become productive on 11 March. Their first six working days are at 50% productivity. Under the approved automation interpretation, a contractor in ramp-up processes 225 records per working day after automation goes live, then 450 records per working day after completing the ramp.

| Contractors | E-cards by 31 Mar | Expected lives without e-card | Cost through 31 Mar |
|---:|---:|---:|---:|
| 6 | 44,778.81 | 221.19 | ₹194,400 |
| 7 | 44,816.30 | 183.70 | ₹226,800 |
| **8** | **44,820.00** | **180.00** | **₹259,200** |
| 9 | 44,820.00 | 180.00 | ₹291,600 |
| 10 | 44,820.00 | 180.00 | ₹324,000 |

Eight is the minimum contractor count tested that reaches the maximum modelled 31 March result. The eighth contractor adds 3.70 expected e-cards compared with seven and reduces peak backlog by 450 records (from 6,158.4 to 5,708.4). This is a modest marginal coverage gain, but it reaches the modelled maximum at lower cost than hiring nine or ten. Nine and ten contractors add no e-cards by the cutoff and are not recommended.

**Five-day-late sensitivity:** if the decision slips to 11 March, the first productive day moves to 16 March. The same eight-contractor scenario forecasts 44,630.80 e-cards and 369.20 expected lives without cards, compared with 44,820 and 180 under the 6 March decision. Cost falls to ₹201,600 because fewer paid working days remain; this is not a better outcome because the forecast shortfall more than doubles.

## Decision 2 — HR validation templates

**Recommendation: send templates to Clients A, B, C, R and W.** The approved lead time is seven calendar days. The latest send dates are:

| Client | Lives | Data expected | Send no later than |
|---|---:|---|---|
| Client R | 1,100 | 4 Mar 2027 | **25 Feb 2027** |
| Client W | 700 | 11 Mar 2027 | **4 Mar 2027** |
| Client A | 12,000 | 18 Mar 2027 | **11 Mar 2027** |
| Client B | 9,000 | 20 Mar 2027 | **13 Mar 2027** |
| Client C | 6,000 | 22 Mar 2027 | **15 Mar 2027** |

The scenario search evaluated all 15,504 combinations of five clients among the 20 eligible under the approved seven-calendar-day rule. Several combinations tie on the modelled e-card outcome and peak backlog. A/B/C/W plus one of R, V or Y reaches 44,820 e-cards with a 5,708.4 peak backlog. R is selected as the tie-breaker because it is a 1,100-life client with the earliest send-by date among those tied alternatives. A, B and C are included because they are the largest late-arriving cohorts; W and R add eligible earlier cohorts. This is a defensible choice among tied outcomes, not a uniquely optimal set.

## Decision 3 — Bulk-validation automation

**Recommendation: request automation on 15 February 2027.** The build starts on 1 March, the tenth working day is 11 March, and automation is available on 12 March under approved convention U7.

With eight contractors and the selected templates, automation increases the 31 March forecast from **44,485.92 to 44,820.00 e-cards**, an incremental **334.08 expected e-cards**. It reduces peak backlog from **10,660.70 to 5,708.40 records** and advances the last upload from 1 April to 30 March. This is meaningful operational value, but it does not eliminate the remaining 180-life risk. The assignment does not specify automation development cost, so approval should be conditional on the product team confirming delivery capacity, implementation effort and cost.

## Plan B — prevent the 180-life shortfall

The model's 180-life gap is concentrated in the two latest large client cohorts:

- **Client B:** 9,000 lives; forecast 8,892 e-cards — 108 expected lives at risk.
- **Client C:** 6,000 lives; forecast 5,928 e-cards — 72 expected lives at risk.

Both receive the HR template, reducing the modelled error rate to 6%. Nova catches 80% of erroneous records, so 20% of residual errors are missed on the first pass. The resulting expected residual is 1.2% of each cohort (6% × 20%): 108 for B and 72 for C. Under the standard four-calendar-day insurer rejection plus three-calendar-day HR correction cycle, records first discovered after rejection return too late for the base-case 31 March e-card deadline.

**Prevention and escalation actions:**

1. Assign a named quality lead to Client B and Client C before their data dates. Complete a second-pass, exception-focused review of both files before upload, targeting name, date-of-birth and dependent completeness.
2. Return identified issues to HR on the same day. For Client B's 20 March file, target clean corrected data by 23 March; for Client C's 22 March file, target 25 March. These are operational targets aligned with the three-calendar-day correction assumption.
3. Revalidate and upload corrected records immediately, with **26 March as the base-case last safe upload date**. The 27 March date is only the retained alternative if 1 April e-card generation is accepted.
4. Reconcile member IDs daily across Nova upload, insurer endorsement, rejection, HR correction and e-card issuance. Escalate any missed HR return or insurer turnaround on the day it occurs.
5. Give client HR a member-level exception list showing the affected IDs, issue, owner and next update time. Do not tell an employee their cover is active until the e-card is confirmed.

The second-pass review is a proposed operational control, not a quantified model lever. Its detection effectiveness, staffing requirement and client turnaround must be confirmed; it must not be presented as a guaranteed recovery. If an issue is discovered only after insurer rejection, request expedited HR and insurer handling immediately, but do not assume the standard service levels can be shortened.

## Budget and rationale

The eight-contractor plan costs **₹259,200**: 8 people × 18 paid working days × ₹1,800, from 11 March through 31 March inclusive, excluding Sundays. It is the lowest contractor count that achieves the maximum modelled 31 March e-card result. The eighth contractor's incremental coverage benefit is small, so leadership should view it as a limited capacity buffer, not as a standalone solution to the final 180 lives. Automation contributes a further 334.08 expected e-cards and materially reduces peak backlog relative to the same staffing/template plan without automation. No automation build cost is supplied; confirm it before final approval.

## Why not hire all ten contractors?

The model shows that nine and ten contractors produce no additional e-cards over eight by 31 March, while adding ₹32,400 and ₹64,800 respectively. The binding issue for the final 180 expected lives is the residual error and correction/insurer turnaround in Clients B and C. The recovery action should therefore target those records before upload rather than simply add general processing capacity.

## Where did you disagree with AI, and why?

**Illustrative — candidate to confirm.** This reflection is not yet verified as a recommendation the AI actually made, and it is not a quotation, timestamp or reconstructed chat message.

### Challenging the assumption that maximum staffing means maximum outcome

During the staffing analysis, the maximum-capacity option under consideration was to hire all 10 available contractors to maximise processing capacity and reduce deadline risk. I challenged that option rather than automatically accepting maximum headcount.

The model comparison showed:

| Contractors | E-cards by 31 March | Contractor cost |
|---:|---:|---:|
| 8 | 44,820 | ₹259,200 |
| 9 | 44,820 | ₹291,600 |
| 10 | 44,820 | ₹324,000 |

The additional contractors did not improve the modelled e-card outcome. Hiring 9 instead of 8 would add ₹32,400, while hiring 10 instead of 8 would add ₹64,800, without increasing the forecast number of e-cards.

My conclusion was that the decision should be based on marginal operational benefit rather than simply maximising headcount. I selected 8 contractors as the minimum tested staffing level that reached the modelled maximum outcome, while acknowledging that the plan still left 180 lives without e-cards by 31 March.

**Confirmation status: awaiting candidate confirmation.** If this genuinely reflects the candidate's interaction with AI, remove the illustrative label and retain the first-person reflection. If it does not, keep it clearly marked as an example and leave the genuine-disagreement field pending. The supporting note and existing AI reference are recorded in [research/ai-collaboration-log.md](../research/ai-collaboration-log.md).

## Model limitations

- Fractional volumes are expected values from percentage-based error assumptions, not actual person-level counts.
- The model does not prove the second-pass review's detection rate or include an automation development cost.
- The last upload date is a queue outcome; it does not guarantee that every uploaded record will result in an active e-card by 1 April.
- Confirm the actual insurer cutoff, HR correction service levels and available QA staffing before execution.
