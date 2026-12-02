# Part C — Decisions and Plan B

## Objective and operating rule

The objective is to maximise the number of lives with an active e-card by 1 April 2027, while being explicit about any lives that cannot safely meet the deadline. The base case treats 31 March as the e-card generation cutoff (U3). Uploads, endorsements and e-card generation use calendar-day turnarounds; operations capacity runs Monday–Saturday, with Sunday off. The queue is FIFO.

## Decision 1 — Contractor capacity

**Provisional scenario to validate:** hire 8 contract associates, with the hiring decision on **6 March 2027**. Under U4, contractors become productive five calendar days after the decision (11 March) and work at 50% of the 300-record baseline for their first six working days, then at full productivity. Under U8, cost is counted from the first productive day through 31 March, inclusive.

The prior engine scenario reported a contractor cost of **₹259,200**: 8 contractors × 18 paid working days × ₹1,800. This arithmetic is reproducible, but the associated coverage result remains provisional until the engine and workbook are independently reconciled.

**Five-day-late sensitivity:** rerun the model with the decision date moved from 6 March to 11 March. The operational consequence is a later productive start and fewer contractor-days before the cutoff. Do not reuse a previously reported sensitivity number unless it is regenerated from the repaired model.

**Decision trigger:** approve the contractor count and date only after the validated model shows the marginal lives saved per additional contractor and confirms the cost. If the model indicates that extra contractors do not improve deadline coverage because another bottleneck dominates, do not hire beyond the useful capacity.

## Decision 2 — HR validation templates

**Provisional selection:** Clients A, B, C, Y and W, subject to a fresh eligibility and impact calculation.

The template reduces the incoming error rate from 15% to 6% when sent at least seven calendar days before the client's data date (U6). It can be used for no more than five clients. Prioritise clients using three factors: number of lives, whether the seven-day lead time is still achievable, and the amount of revalidation capacity that avoiding errors would save.

| Client | Lives | Expected data date | Latest base-case send date |
|---|---:|---|---|
| Client A | 12,000 | 18 Mar 2027 | 11 Mar 2027 |
| Client B | 9,000 | 20 Mar 2027 | 13 Mar 2027 |
| Client C | 6,000 | 22 Mar 2027 | 15 Mar 2027 |
| Client Y | 1,100 | 13 Mar 2027 | 6 Mar 2027 |
| Client W | 700 | 11 Mar 2027 | 4 Mar 2027 |

These are latest send dates under the approved calendar-day convention. They are not proof that this is the optimal five-client set. Before final submission, rerun the template-combination search against the repaired engine and retain the selected set only if it remains best under the agreed objective.

## Decision 3 — Bulk validation automation

**Provisional decision:** request automation on **15 February 2027**. Under U7, build starts on 1 March, counts ten working days Monday–Saturday, and goes live on the next working day after day ten. The previously reported go-live date is **12 March 2027**.

Under U5, the base automation rate is 450 records per associate per day; contractors remain at 225 during their first six working days and then reach 450. Compare the automation scenario with the same hiring/template scenario without automation. The decision should be based on incremental lives e-carded by the cutoff, not on throughput alone.

## Plan B — protect employees when the forecast is below 100%

Plan B starts as soon as the daily forecast shows that any client cohort is unlikely to receive an e-card by 31 March.

1. **Daily exception list:** Operations publishes a client-wise list of lives awaiting HR correction, revalidation, insurer endorsement or e-card generation. Every exception has an owner, next action and due date.
2. **HR escalation:** The KAM contacts the client HR owner on the day an expected correction is missed. The KAM escalates to the client HR lead and Nova Operations Lead when the delay threatens the last safe processing date.
3. **Insurer escalation:** Any clean upload not endorsed within the stated four-calendar-day turnaround is escalated to the insurer relationship owner immediately; the affected member IDs are tracked separately.
4. **Employee communication:** Client HR receives a factual, member-level exception report. Employees are not told that coverage is active until endorsement and e-card generation are confirmed.
5. **Executive escalation:** Any life forecast to miss the cutoff is raised to Nova's Operations Head and CEO with the count, client, reason, owner, recovery action and next update time. Do not promise cashless access without a confirmed active e-card.
6. **Recovery capacity:** Reallocate trained capacity to the oldest deadline-critical queue while preserving FIFO within the agreed priority groups. Any departure from FIFO must be recorded with a reason and approved by the Operations Lead.
7. **Daily close:** At end of each working day, reconcile uploaded, endorsed, rejected, corrected, revalidated and e-carded counts. The next day's plan is based on this reconciliation, not on a manually edited headline number.

## Budget and rationale

The provisional eight-contractor scenario costs ₹259,200 under the inclusive 31 March payment convention. This is a bounded, time-limited capacity investment against a high-consequence failure: employees may be unable to use cashless treatment at policy start if their e-card is not active. The cost should be approved only after the repaired model demonstrates the incremental coverage attributable to contractors and confirms that hiring earlier is feasible. If the marginal contractor adds little coverage, preserve the budget and use it for targeted escalation or other recovery actions that demonstrably move deadline-critical records.

## AI recommendation rejected

A recommendation to treat the previously reported combined scenario as fully validated and immediately present 44,820 as a guaranteed outcome is rejected. The workbook binary and its committed builder were not in sync, and the prior audit identified formula errors and a suspected dependency cycle. A model output is not decision evidence until the workbook can be regenerated and its daily results reconciled independently against the Python engine.
