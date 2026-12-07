# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, fields, models
from odoo.exceptions import UserError

from .employee_in_house_training import SYNC_CONTEXT_KEY


class EmployeeTraining(models.Model):
    _inherit = "employee_training"

    # Link to the in-house training activity that created the record
    in_house_training_id = fields.Many2one(
        comodel_name="employee_in_house_training",
        string="In-House Training",
        readonly=True,
        copy=False,
        index=True,
        ondelete="restrict",
        help="In-house training activity that created this record. "
        "Participants and test results of such a record can not be "
        "changed.",
    )

    def write(self, vals):
        """Refuse to change the in-house link outside the synchronization.

        :param vals: Values to write.
        :return: Result of the standard write.
        :raises UserError: If ``in_house_training_id`` is changed
            without the synchronization context flag.
        """
        if "in_house_training_id" in vals and not self.env.context.get(
            SYNC_CONTEXT_KEY
        ):
            error_message = _(
                """
Context: Update employee training
Problem: The in-house training link can not be changed
Solution: Create a new employee training instead
"""
            )
            raise UserError(error_message)
        return super().write(vals)
