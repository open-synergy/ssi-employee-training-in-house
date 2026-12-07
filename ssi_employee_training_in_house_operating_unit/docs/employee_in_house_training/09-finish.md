# Finish Employee In-House Training

> **Module:** `ssi_employee_training_in_house_operating_unit`\
> **Extends:** ssi_employee_training_in_house — model `employee_in_house_training`, aksi
> `09-finish`

## Additional Post-Condition

- The **Employee Training** record created by the activity has the same **Operating
  Unit** as the activity, not the default operating unit of the user who pressed
  **Done**. When the activity has no operating unit, the record has none either.
- The record is listed for the users of that operating unit who belong to the group
  _Employee Training / Operating Unit_.
