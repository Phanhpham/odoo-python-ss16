from odoo import models, fields


class Employee(models.Model):
    _name = 'employee.management'
    _description = 'Employee Management'


name = fields.Char(
    string='Employee Name',
    required=True
)


position = fields.Selection(
    selection=[
        ('manager', 'Manager'),
        ('developer', 'Developer'),
        ('hr', 'HR'),
    ],
    string='Position',
    required=True,
    default='developer'
)


salary = fields.Float(
    string='Salary',
    required=True,
    default=1000.0
)


start_date = fields.Date(
    string='Start Date',
    default=fields.Date.today
)
