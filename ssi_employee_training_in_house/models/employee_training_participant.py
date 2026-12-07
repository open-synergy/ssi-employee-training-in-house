# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, models
from odoo.exceptions import UserError

from .employee_in_house_training import SYNC_CONTEXT_KEY

GUARDED_FIELDS = (
    "employee_id",
    "training_id",
    "pre_test_score",
    "pre_test_submitted",
    "pre_test_start_time",
    "pre_test_end_time",
    "post_test_score",
    "post_test_submitted",
    "post_test_start_time",
    "post_test_end_time",
)


class EmployeeTrainingParticipant(models.Model):
    _inherit = "employee_training_participant"

    def _raise_in_house_locked(self):
        """Raise the error shown when a locked participant is changed.

        :raises UserError: Always.
        """
        error_message = _(
            """
Context: Update employee training participant
Problem: Participants and test results come from an in-house training
Solution: Change the in-house training instead
"""
        )
        raise UserError(error_message)

    def _is_in_house_locked(self):
        """Tell whether any participant belongs to an in-house training.

        :return: ``True`` if one of the participants is part of an
            employee training created by an in-house training.
        :rtype: bool
        """
        return any(self.sudo().mapped("training_id.in_house_training_id"))

    @api.model_create_multi
    def create(self, vals_list):
        """Refuse to add a participant to an in-house employee training.

        :param vals_list: List of values of the new participants.
        :return: The new participants.
        :raises UserError: If a participant is added to an employee
            training created by an in-house training, outside the
            synchronization.
        """
        if not self.env.context.get(SYNC_CONTEXT_KEY):
            training_ids = [
                vals["training_id"] for vals in vals_list if vals.get("training_id")
            ]
            trainings = self.env["employee_training"].sudo().browse(training_ids)
            if any(trainings.mapped("in_house_training_id")):
                self._raise_in_house_locked()
        return super().create(vals_list)

    def write(self, vals):
        """Refuse to change the participant or the test results.

        :param vals: Values to write.
        :return: Result of the standard write.
        :raises UserError: If a guarded field is written on a
            participant of an in-house employee training, outside the
            synchronization. The certificate stays editable.
        """
        guarded = set(vals) & set(GUARDED_FIELDS)
        if guarded and not self.env.context.get(SYNC_CONTEXT_KEY):
            target = (
                self.env["employee_training"].sudo().browse(vals.get("training_id"))
            )
            if self._is_in_house_locked() or target.in_house_training_id:
                self._raise_in_house_locked()
        return super().write(vals)

    def unlink(self):
        """Refuse to remove a participant of an in-house employee training.

        :return: Result of the standard unlink.
        :raises UserError: If the participant is part of an in-house
            employee training, outside the synchronization.
        """
        if not self.env.context.get(SYNC_CONTEXT_KEY) and self._is_in_house_locked():
            self._raise_in_house_locked()
        return super().unlink()
