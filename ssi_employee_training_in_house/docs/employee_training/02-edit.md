# Edit Employee Training

> **Module:** `ssi_employee_training_in_house`\
> **Extends:** ssi_employee_training — model `employee_training`, aksi `02-edit`

## Modified Validation

- When the record was created by an in-house training (the **In-House Training** field
  is filled), its participants and test results can not be changed. Adding or removing a
  participant, changing the employee, and changing a pre-test or post-test score,
  submitted status or time are refused, and the **Participants** tab is read-only.
- The **Certificate** of a participant can still be uploaded or replaced.
- The **In-House Training** link itself can not be changed.
