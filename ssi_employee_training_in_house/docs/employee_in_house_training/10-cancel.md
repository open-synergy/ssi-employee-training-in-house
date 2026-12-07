# Cancel Employee In-House Training

> **Module:** `ssi_employee_training_in_house`\
> **Extends:** ssi_employee_in_house_training — model `employee_in_house_training`, aksi
> `10-cancel`

## Additional Post-Condition

- When the activity already created an **Employee Training** (it was finished before),
  that record is cancelled too, with the same cancel reason. A record that is already
  cancelled is left as it is.
