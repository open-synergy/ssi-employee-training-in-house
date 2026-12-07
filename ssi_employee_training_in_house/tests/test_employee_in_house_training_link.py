# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestEmployeeInHouseTrainingLink(YamlTransactionCase):
    """Cover the link between in-house trainings and employee trainings."""

    def test_employee_in_house_training_link(self):
        """Run the YAML scenarios of the training record creation."""
        self.run_yaml_scenario("test_data_employee_in_house_training_link.yaml")

    def test_action_open_employee_training_returns_action(self):
        """Assert the window action returned by the stat button.

        Pure Python -- trigger P1 (L-01: the ``call`` action discards
        the return value, so YAML cannot assert the action dict).
        """
        obj_type = self.env["employee_training_type"]
        obj_in_house_type = self.env["employee_in_house_training_type"]
        training_type = obj_type.create({"name": "ETIH P1 Type", "code": "ETIH-P1"})
        in_house_type = obj_in_house_type.create(
            {"name": "ETIH P1 In-House Type", "code": "ETIH-P1"}
        )
        training = self.env["employee_training"].create(
            {
                "type_id": training_type.id,
                "organizer_id": self.env.company.partner_id.id,
                "date_start": "2026-10-01",
                "date_end": "2026-10-02",
            }
        )
        in_house = self.env["employee_in_house_training"].create(
            {
                "type_id": in_house_type.id,
                "date_start": "2026-10-01",
                "date_end": "2026-10-02",
                "employee_training_id": training.id,
            }
        )
        action = in_house.action_open_employee_training()
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "employee_training")
        self.assertEqual(action["res_id"], training.id)
