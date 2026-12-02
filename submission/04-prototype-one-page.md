# Employee self-verification prototype — one-page explanation

## The problem

The assignment says many incoming data errors originate in employee details: incorrect dates of birth, missing spouses or children, and misspelt names. A formal email asking employees to verify a spreadsheet is easy to ignore. The prototype turns the task into a short, phone-friendly check that employees can complete themselves before HR sends the final file to Nova.

## The hook: why open it within 24 hours?

The landing screen explains that the employee's health cover is being prepared for the new policy year and asks them to confirm a few details now to avoid correction delays later. It shows a synthetic team progress indicator (for example, “78% of your team has verified”) to make completion visible and time-bounded. The prototype uses fictional demonstration data only.

## The social reward

Employees see aggregate team completion progress and a simple “verified” confirmation. The design rewards completion, not disclosure: it does not display names of employees who have not completed the task, rank people by personal information, or expose anyone's dependent details. HR can use the aggregate completion rate to send a neutral reminder to the whole team.

## The journey and data export

1. Employee opens the mobile page.
2. Employee reviews their own synthetic profile.
3. Employee corrects name/date-of-birth fields if needed.
4. Employee can add or edit dependent rows.
5. Employee confirms the declaration and submits.
6. HR downloads a clean CSV with one row per covered person using the prototype schema: `member_id, employee_id, member_type, full_name, date_of_birth, relationship, verification_status`.

The included prototype runs locally in a browser and exports a CSV. It does not connect to Nova, an insurer, an HRIS, WhatsApp or any external service.

## Guardrails

- Never request diagnoses, medical history, claims, prescriptions or other health details.
- Never expose one employee's profile or dependent information to another employee.
- Never publish individual completion status or use public shaming.
- Use only synthetic data in this demonstration.
- In a real deployment, authenticate employees, restrict HR access by role, encrypt data in transit and at rest, define retention/deletion rules, and obtain privacy/legal approval before collecting personal information.
- Do not represent a submitted record as insurer-approved or as proof of active coverage.

## Impact and pilot measurement

The assignment's baseline error rate is 15%. The prototype does not claim a proven reduction. A pilot should compare the proportion of records requiring correction in a matched group using the tool against a comparable group using the existing HR spreadsheet process. Measure: completion rate within 24 hours, percentage of records with a correction request, missing-dependent rate, DOB/name mismatch rate, and median time from HR submission to clean upload. The target should be set after observing a baseline; the model's 6% template error rate is a separate assignment lever and must not be attributed to this prototype without pilot evidence.
