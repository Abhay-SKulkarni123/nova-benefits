# Employee self-verification prototype — one-page explanation

## The problem

The assignment describes errors in employee and dependent information, including incorrect dates of birth, missing dependents and misspelt names. A spreadsheet sent by email can be easy to overlook and creates avoidable back-and-forth between employees, HR and Nova. This prototype turns the check into a short, phone-friendly task employees can complete before HR sends the final file to Nova.

## The hook: why complete it promptly?

The landing screen explains that the employee's health cover is being prepared for the new policy year and asks them to confirm their details now to reduce correction delays later. It presents the task as a quick check and uses a clearly labelled sample team-progress indicator. The displayed progress is fictional demonstration content, not live company or employee data; the prototype does not claim that 78% of a real workforce has completed verification.

## The social reward

The sample progress indicator provides aggregate social proof and makes completion visible without exposing individual records. The design rewards completion, not disclosure: it does not show names of employees who have not completed the task, rank people by personal information or expose anyone's dependent details. In a real pilot, HR could use an aggregate completion rate to send a neutral reminder to the whole group.

## The journey and export

1. Employee opens the mobile-friendly page.
2. Employee reviews their synthetic profile, including employee and member identifiers, name and date of birth.
3. Employee corrects their own details if needed.
4. Employee can add or remove dependent rows and enter each dependent's name, date of birth and relationship.
5. Employee reviews and confirms the details.
6. The local prototype exports a CSV with one row per covered person using this demonstration schema: `member_id, employee_id, member_type, full_name, date_of_birth, relationship, verification_status`.

The prototype runs locally in a browser and uses fictional sample data. It does not connect to Nova, an insurer, an HRIS, WhatsApp or any external service.

## Guardrails

- Do not request diagnoses, medical history, claims, prescriptions or other health details.
- Do not expose one employee's profile or dependent information to another employee.
- Do not publish individual completion status or use public shaming.
- Use synthetic data only in this demonstration.
- In a real deployment, authenticate employees, restrict HR access by role, encrypt data in transit and at rest, define retention/deletion rules, and obtain privacy/legal approval before collecting personal information.
- Do not represent a submitted record as insurer-approved or as proof of active coverage.

## Impact and pilot measurement

The assignment's baseline incoming error rate is 15%. The prototype does not claim a proven reduction in that rate. A pilot should compare the proportion of records requiring correction in a group using the tool with a comparable group using the existing HR spreadsheet process. Measure completion within 24 hours, percentage of records requiring correction, missing-dependent rate, name/date-of-birth mismatch rate, and median time from HR submission to clean upload. Set a reduction target only after observing a baseline. The model's 6% error rate for clients using the HR validation template is a separate assignment lever and must not be attributed to this prototype without pilot evidence.
