# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, fields, models
from odoo.exceptions import UserError

from odoo.addons.ssi_decorator import ssi_decorator

# Context flag that lets the code of this module write the participant
# and the in-house link of an employee training that it owns.
SYNC_CONTEXT_KEY = "employee_training_in_house_sync"


class EmployeeInHouseTraining(models.Model):
    _inherit = "employee_in_house_training"

    # Link to the employee training record created when the activity is done
    employee_training_id = fields.Many2one(
        comodel_name="employee_training",
        string="Employee Training",
        readonly=True,
        copy=False,
        ondelete="restrict",
        help="Employee training record created when this activity is "
        "done. It holds the participants that reached the attendance "
        "threshold.",
    )

    def _escape_like(self, value):
        """Escape the wildcards of a value used with ``=ilike``.

        :param value: Text to match literally.
        :return: The text with ``\\``, ``%`` and ``_`` escaped.
        :rtype: str
        """
        return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")

    def _get_employee_training_type(self):
        """Find the employee training type that matches the activity type.

        The code of the activity type is tried first. When no active
        employee training type has that code, the name is compared
        case-insensitively.

        :return: The single matching ``employee_training_type`` record.
        :raises UserError: If no type, or more than one type, matches.
        """
        self.ensure_one()
        obj_type = self.env["employee_training_type"]
        in_house_type = self.type_id
        by_code = obj_type.browse()
        if in_house_type.code and in_house_type.code != "/":
            by_code = obj_type.search([("code", "=", in_house_type.code)])
        if len(by_code) == 1:
            return by_code
        if len(by_code) > 1:
            by_name = by_code
        else:
            criteria = [
                ("name", "=ilike", self._escape_like(in_house_type.name or "")),
            ]
            by_name = obj_type.search(criteria)
        if len(by_name) == 1:
            return by_name
        if not by_name:
            problem = _("No employee training type matches the activity type")
            solution = _(
                "Create an employee training type with the same code or "
                "name as the activity type"
            )
        else:
            problem = _("More than one employee training type matches")
            solution = _(
                "Keep a single employee training type with the same code or "
                "name as the activity type"
            )
        error_message = (
            _(
                """
Context: Finish in-house training
Database ID: %s
Problem: %s
Solution: %s
"""
            )
            % (self.id, problem, solution)
        )
        raise UserError(error_message)

    def _prepare_employee_training_participant_data(self, participant):
        """Build the values of one employee training participant.

        :param participant: ``employee_in_house_training_participant``
            record that passed the attendance threshold.
        :return: Values with the employee and the pre-test and post-test
            result copied as they are.
        :rtype: dict
        """
        self.ensure_one()
        result = {"employee_id": participant.employee_id.id}
        for test_type in ("pre", "post"):
            for suffix in ("score", "submitted", "start_time", "end_time"):
                field_name = "%s_test_%s" % (test_type, suffix)
                result[field_name] = participant[field_name]
        return result

    def _prepare_employee_training_data(self):
        """Build the values of the employee training of the activity.

        :return: Values for ``employee_training``. The document number
            is not copied, so the record takes its own number.
        :rtype: dict
        """
        self.ensure_one()
        participants = self.participant_ids.filtered(lambda r: r.is_attendance_passed)
        return {
            "type_id": self._get_employee_training_type().id,
            "date_start": self.date_start,
            "date_end": self.date_end,
            "material": self.material,
            "material_name": self.material_name,
            "material_url": self.material_url,
            "organizer_id": self.company_id.partner_id.id,
            "company_id": self.company_id.id,
            "in_house_training_id": self.id,
            "participant_ids": [
                (0, 0, self._prepare_employee_training_participant_data(participant))
                for participant in participants
            ],
        }

    @ssi_decorator.pre_done_check()
    def _01_check_employee_training_type(self):
        """Refuse to finish an activity whose type cannot be mapped."""
        self.ensure_one()
        self._get_employee_training_type()

    @ssi_decorator.post_done_action()
    def _02_create_employee_training(self):
        """Create the employee training and bring it to the done state.

        The record is opened and finished directly, so it needs no
        approval. Its participants are the ones that reached the
        attendance threshold.
        """
        self.ensure_one()
        context = {"bypass_policy_check": True, SYNC_CONTEXT_KEY: True}
        obj_training = self.env["employee_training"].with_context(**context)
        training = obj_training.create(self._prepare_employee_training_data())
        training.action_open()
        training.action_done()
        self.write({"employee_training_id": training.id})

    @ssi_decorator.post_cancel_action()
    @ssi_decorator.post_terminate_action()
    def _02_cancel_employee_training(self):
        """Cancel the employee training of the activity, if any.

        Run by the post cancel and post terminate hooks. The cancel
        reason of the activity is passed on when it has one.
        """
        self.ensure_one()
        training = self.employee_training_id
        if not training or training.state == "cancel":
            return
        context = {"bypass_policy_check": True, SYNC_CONTEXT_KEY: True}
        training.with_context(**context).action_cancel(
            cancel_reason=self.cancel_reason_id
        )

    def action_open_employee_training(self):
        """Open the form of the employee training of the activity.

        :return: Window action that shows the employee training.
        :rtype: dict
        """
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": _("Employee Training"),
            "res_model": "employee_training",
            "res_id": self.employee_training_id.id,
            "view_mode": "form",
            "views": [(False, "form")],
            "target": "current",
        }
