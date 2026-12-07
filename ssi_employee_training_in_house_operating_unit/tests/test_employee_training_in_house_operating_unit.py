# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestEmployeeTrainingInHouseOperatingUnit(YamlTransactionCase):
    """Cover the operating unit of the training made from an activity."""

    def test_employee_training_in_house_operating_unit(self):
        """Run the YAML scenarios of the operating unit propagation."""
        self.run_yaml_scenario(
            "test_data_employee_training_in_house_operating_unit.yaml"
        )
