from odoo import models, fields

class Employee(models.Model):
    _name = 'hr.employee.management'
    _description = 'Employee Management'

    employee_name = fields.Char(
        string='Employee Name',
        required=True
    )

    employee_status = fields.Selection(
        selection=[
            ('active', 'Active'),
            ('inactive', 'Inactive')
        ],
        string='Status',
        required=True,
        default='active'
    )
