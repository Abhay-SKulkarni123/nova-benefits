# Nova Benefits — Submission folder

## Final submission documents

1. `01-CEO-summary.md` — five-sentence executive summary.
2. `02-decisions-and-plan-b.md` — Part C decisions, trade-offs, risks and Plan B.
3. `03-assumptions.md` — source facts, approved conventions and model limitations.
4. `04-prototype-one-page.md` — employee self-verification prototype explanation.

## Validated model and evidence

- The current Python engine suite passes 13/13 tests; the optional Pipeline Ageing Tracker Python suite passes 6/6 tests and its date-selector UI suite passes 9/9 tests.
- The regenerated workbook was recalculated and saved in Microsoft Excel 16.0. Current evidence records 782 daily engine-to-workbook comparisons with 0 mismatches, 26/26 workbook integrity checks and overall status PASS.
- The recommended scenario is documented in `decisions/2-decision-log.md` and supported by `capacity-model/validation/`.
- The recommended scenario forecasts 44,820 e-cards by 31 March, leaving 180 expected lives without e-cards; contractor cost is ₹259,200.
- The base-case last safe clean upload is 26 March 2027. The last safe errored-record arrival is 23 March for the caught path and 19 March for the missed path; use 19 March if the detection path is unknown. Arithmetic and engine verification are in [research/calculations.md](../research/calculations.md).
- The employee-verification prototype is at `employee-verification/index.html`. It uses synthetic demonstration data and runs locally in a browser.
- The optional Pipeline Ageing Tracker is in `pipeline-ageing-tracker/` and uses model-generated aggregates only.

## External verification checklist — still candidate action

- [ ] Confirm that the ChatGPT URL recorded in the root README opens for the intended recipient. It is retained only as a collaboration reference; public shareability has not been verified. If it does not open, provide a genuine shareable URL. Do not invent a replacement.
- [ ] Confirm the illustrative AI-disagreement reflection in `02-decisions-and-plan-b.md` against the stored conversation. If it is genuine, remove the illustrative label; if not, keep it marked as an example and leave the genuine-disagreement field pending.
- [ ] Enter the actual assignment email receipt timestamp below from the original email. Do not infer it from the project start date, repository history, or conversation date.
- [ ] Calculate the 72-hour deadline from that timestamp and enter it below.
- [ ] Complete a final manual visual review of the recalculated workbook's key sheets, inputs and formulas.
- [ ] Run the prototype locally and manually test employee/dependent editing, required-field validation, confirmation and CSV export.
- [ ] Complete a manual visual/responsive review of the optional tracker in a browser.
- [ ] Confirm all final attachments and links are included in one reply to the assignment recipient.

## Recipient and deadline

The assignment specifies one email reply to `hari_shankar@nova-benefits.com` within 72 hours of the actual assignment email receipt.

| Pending input | Value |
|---|---|
| Actual assignment email receipt timestamp | `PENDING — enter from the original email` |
| Calculated 72-hour submission deadline | `PENDING — receipt timestamp + 72 hours` |

## Handling and privacy

Do not include the original assignment PDF or the private interview/project guide in the public repository. Keep synthetic prototype data only; never enter real employee or health information.
