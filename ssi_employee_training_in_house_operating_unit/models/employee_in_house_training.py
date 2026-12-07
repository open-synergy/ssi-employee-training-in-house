# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import models


# Propagates the operating unit of the in-house training to the
# employee training created when the activity is done. Without it the
# record would take the default operating unit of the user who pressed
# the Done button. The participants of that record are detail records
# and follow their training, so nothing is propagated to them.
class EmployeeInHouseTraining(models.Model):
    _inherit = "employee_in_house_training"

    def _prepare_employee_training_data(self):
        """Add the operating unit of the activity to the training values.

        The activity is the only source of the operating unit, so an
        empty operating unit is copied as empty instead of falling back
        to the default operating unit of the current user.

        :return: Values for ``employee_training`` with the operating
            unit of the activity.
        :rtype: dict
        """
        res = super()._prepare_employee_training_data()
        res["operating_unit_id"] = self.operating_unit_id.id
        return res
