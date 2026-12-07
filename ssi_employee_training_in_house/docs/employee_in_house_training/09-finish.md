# Finish Employee In-House Training

> **Module:** `ssi_employee_training_in_house`\
> **Extends:** ssi_employee_in_house_training — model `employee_in_house_training`, aksi
> `09-finish`

## Modified Validation

- **Done** fails when no employee training type matches the type of the activity. The
  type is matched by code first, then by name (ignoring upper and lower case). It also
  fails when the name matches more than one employee training type. The activity then
  stays **On Progress** and no employee training is created.

## Additional Post-Condition

- One **Employee Training** record is created automatically, with status **Done**. It
  has its own document number, the type, dates, organizer (the company) and material of
  the activity, and it needs no approval.
- Its participants are the activity participants whose attendance reached the
  **Attendance Threshold**, with the pre-test and post-test scores, submitted status and
  times copied as they are. When nobody reaches the threshold the record is still
  created, without participants.
- The **Employee Training** button appears in the button box of the activity and opens
  the record.
- When the activity is finished again after a cancel and restart, a new employee
  training is created and the button opens the new one.

## Related Views

- **Employee Training** button (button box of the activity form): opens the employee
  training created by the activity. It is hidden while no record exists.
