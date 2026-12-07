# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Employee Training In-House",
    "version": "14.0.1.0.1",
    "category": "Human Resource",
    "summary": "Create the employee training record when an in-house "
    "training is done",
    "author": "OpenSynergy Indonesia, PT. Simetri Sinergi Indonesia",
    "website": "https://simetri-sinergi.id",
    "license": "AGPL-3",
    "depends": [
        "ssi_employee_training",
        "ssi_employee_in_house_training",
    ],
    "data": [
        "views/employee_in_house_training_views.xml",
        "views/employee_training_views.xml",
    ],
    "demo": [],
    "application": False,
    "installable": True,
    "auto_install": False,
}
