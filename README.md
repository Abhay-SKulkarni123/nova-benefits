# Nova Benefits — Renewal Rush 45K

## Phase 1 status

The capacity model is implemented and independently validated. The Python engine and formula-driven workbook are aligned on the active combined scenario. The workbook and evidence are in `model/` and `capacity-model/validation/`.

## Phase 2 status

**Model-backed leadership recommendations prepared.** The recommended scenario uses 8 contractors, HR templates for Clients A, B, C, R and W, and automation requested on 15 February 2027 and live on 12 March.

| Decision / result | Recommendation |
|---|---:|
| Contractor decision | 6 Mar 2027 |
| Contractors | 8 |
| First productive day | 11 Mar 2027 |
| Template clients | A, B, C, R, W |
| Latest template send dates | R: 25 Feb; W: 4 Mar; A: 11 Mar; B: 13 Mar; C: 15 Mar |
| Automation request / go-live | 15 Feb / 12 Mar |
| Contractor cost through 31 Mar | ₹259,200 |
| E-cards by 31 Mar | 44,820 |
| Lives without e-cards | 180 |

The plan does **not** meet the 31 March target. The modelled shortfall is concentrated in Client B (108 lives) and Client C (72 lives), where residual errors can return too late under the standard insurer and HR correction lags. The proposed Plan B is targeted second-pass pre-upload QA for those two files, with same-day HR correction requests and revalidation/upload by 26 March. This additional QA control is a proposal, not a quantified model lever or a guaranteed recovery.

## Key trade-offs

- 8 contractors is the minimum count that reaches the model's maximum 31 March e-card result. 9 and 10 contractors add no cards by the cutoff.
- If the contractor decision is delayed five days to 11 March, the forecast falls to 44,630.80 e-cards and the shortfall rises to 369.20.
- Automation adds 333.13 expected e-cards versus the same 8-contractor/template scenario without automation and reduces peak backlog by 4,932.50 records.
- All five-client template combinations among the 20 calendar-day-eligible clients were tested (15,504 combinations). Multiple sets tie; A/B/C/R/W is the selected tie-breaker set.

## Rebuild and validate

From the repository root, with Python 3 and `openpyxl` installed:

```bash
python -m unittest model.test_model_engine -v
python -m model.build_workbook
```

Use LibreOffice or Excel to recalculate formulas after rebuilding. The delivered Phase 1 workbook was recalculated, has zero formula errors across all six sheets, and passes all 26 integrity checks.

## Source and modelling boundaries

The assignment PDF remains local and must not be committed. U1–U11 are approved modelling conventions, not source facts. The model uses expected-value fractional record counts; it is a planning simulation, not a person-level roster. Confirm actual insurer cutoffs, HR response SLAs, contractor availability, automation cost and delivery capacity, and QA staffing before execution.
