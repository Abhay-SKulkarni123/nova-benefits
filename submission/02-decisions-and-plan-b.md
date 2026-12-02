# Part C — Decisions and Plan B

## Objective and operating assumptions

The objective is to maximise active e-cards by the base-case cutoff of 31 March 2027, so coverage is active at the start of 1 April. Operations work Monday–Saturday; Sunday has no processing capacity. Data expected on a date is available at the start of that date (U1), one record represents one covered life (U2), and records move through a FIFO queue. Correction and insurer turnaround times are calendar days.

## Decision 1 — Contract hiring

**Decision: approve 8 contractors on 6 March 2027.** They become productive on 11 March, after the five-calendar-day hiring lead time. Their first six working days are at 50% productivity; under the approved automation interpretation they ramp at 225 records per day after automation goes live, then reach 450 records per day.

| Contractors | E-cards by 31 Mar | Lives without e-card | Cost through 31 Mar |
|---:|---:|---:|---:|
| 6 | 44,778.81 | 221.19 | ₹194,400 |
| 7 | 44,816.30 | 183.70 | ₹226,800 |
| **8** | **44,820.00** | **180.00** | **₹259,200** |
| 9 | 44,820.00 | 180.00 | ₹291,600 |
| 10 | 44,820.00 | 180.00 | ₹324,000 |

Eight is the minimum contractor count that reaches the model's maximum 31 March result. The eighth contractor adds only 3.70 expected e-cards versus seven, but reduces peak backlog by 450 records (6,158.4 to 5,708.4). This is a small marginal coverage gain, so the decision is based on achieving the highest modelled coverage with the lowest contractor count that reaches it. Nine and ten add no e-cards by the cutoff and are not recommended.

**If the decision is five days late (11 March):** the first productive day moves to 16 March. The same eight-contractor scenario forecasts 44,630.80 e-cards and 369.20 lives without cards, versus 44,820 and 180 with the 6 March decision. Cost falls to ₹201,600 because fewer paid working days remain; the lower cost is not a better outcome because the forecast shortfall more than doubles.

## Decision 2 — HR validation templates

**Decision: send templates to Clients A, B, C, R and W.** The approved base lead time is seven calendar days. The latest send dates are:

| Client | Lives | Data expected | Send no later than |
|---|---:|---|---|
| Client R | 1,100 | 4 Mar 2027 | **25 Feb 2027** |
| Client W | 700 | 11 Mar 2027 | **4 Mar 2027** |
| Client A | 12,000 | 18 Mar 2027 | **11 Mar 2027** |
| Client B | 9,000 | 20 Mar 2027 | **13 Mar 2027** |
| Client C | 6,000 | 22 Mar 2027 | **15 Mar 2027** |

I tested all 15,504 combinations of five clients among the 20 clients eligible under the approved seven-calendar-day rule. The best deadline result is tied across several combinations. A/B/C/W plus one of R, V or Y reaches 44,820 e-cards with a 5,708.4 peak backlog. I select R as the tie-breaker because it is a 1,100-life client with the earliest send-by date among those tied alternatives. A, B and C are included because they are the largest late-arriving cohorts; W and R add eligible earlier cohorts and reduce avoidable validation rework. This is a modelled choice among tied outcomes, not a uniquely optimal answer.

## Decision 3 — Bulk validation automation

**Decision: request automation on 15 February 2027.** The build starts on 1 March, the tenth working day is 11 March, and automation is available on 12 March.

With eight contractors and the selected templates, automation increases the 31 March forecast from **44,486.87 to 44,820.00 e-cards**, an incremental **333.13 expected e-cards**. It also reduces peak backlog from **10,640.90 to 5,708.40 records** and moves the last upload from 1 April to 30 March. This is meaningful operational value, although it does not eliminate the remaining 180-life risk. The assignment gives no automation development cost, so approval should be conditional on the product team confirming delivery capacity and cost.

## Plan B — prevent the 180-life shortfall

The model's 180-life gap is concentrated in the two latest large client cohorts:

- Client B: 9,000 lives; forecast 8,892 e-cards — **108 at risk**.
- Client C: 6,000 lives; forecast 5,928 e-cards — **72 at risk**.

Both receive the HR template, reducing the modelled error rate to 6%. Twenty per cent of those residual errors are missed by Nova's first validation pass; 1.2% of each cohort (6% × 20%) is therefore 108 and 72 records respectively. Under the standard four-day insurer rejection plus three-day HR correction cycle, those missed errors return too late to be revalidated and e-carded by 31 March.

**Prevent them before upload:**

1. Assign a named quality lead to Client B and Client C before their data dates. Complete a second-pass, 100% exception-focused review of both files before upload, specifically targeting name, date-of-birth and dependent completeness.
2. Return any identified issue to HR on the same day. For Client B's 20 March file, target clean corrected records by 23 March; for Client C's 22 March file, target 25 March. These are three-calendar-day return targets, consistent with the approved correction assumption.
3. Revalidate and upload corrected records immediately, with **26 March as the base-case last safe upload date**. The 27 March date is only the retained alternative if 1 April e-card generation is accepted.
4. Reconcile member IDs daily across Nova upload, insurer endorsement, rejection, HR correction and e-card issuance. Escalate any missed HR return or insurer turnaround breach on the day it occurs.
5. If any record remains at risk, tell client HR exactly which member IDs are pending, why they are pending, the owner and next update time. Do not tell an employee their cover is active until the e-card is confirmed.

This second-pass review is a proposed operational control, not a quantified model lever. Its detection effectiveness and staffing requirement must be confirmed before it is treated as a guaranteed recovery. If an error is only discovered after insurer rejection, request expedited HR and insurer handling immediately, but do not assume the standard SLA can be shortened.

## Budget and rationale

The eight-contractor plan costs **₹259,200**: 8 people × 18 paid working days × ₹1,800, from 11 March through 31 March inclusive. It is the lowest contractor count that achieves the model's maximum 31 March e-card result. The eighth contractor's incremental coverage benefit is small, so leadership should view it as a limited capacity buffer rather than a standalone fix for the final 180 lives. Automation contributes a further 333.13 expected e-cards and halves the peak backlog relative to the same staffing/template plan without automation. No automation build cost is supplied in the assignment; confirm it before final approval.

## Where I disagree with a simplistic AI recommendation

I reject the claim that “hire the maximum ten contractors and the deadline is solved.” The model shows that nine and ten contractors produce no additional e-cards over eight by 31 March, while adding ₹32,400 and ₹64,800 respectively. The binding issue for the final 180 lives is the residual error and correction/insurer turnaround on Clients B and C, so the recovery action must target those records before upload rather than simply add more general capacity.

## Model limitations

All fractional volumes are expected values from percentage assumptions, not actual person-level counts. The model does not prove the second-pass review's detection rate, nor does it include an automation development cost. Confirm the actual insurer cutoff, HR correction SLAs, and available QA staffing before execution.
