from odoo import models, fields, api
from datetime import date


class Revenue(models.Model):
 _name = 'revenue.management'
 _description = 'Revenue Management'


date = fields.Date(string='Date', required=True, default=fields.Date.today)
amount = fields.Float(string='Amount', required=True)
description = fields.Text(string='Description')


@api.model
def create_revenue(self, vals):
 return self.create(vals)


def update_revenue(self, vals):
 self.write(vals)


@api.model
def total_revenue(self, start_date, end_date):
 records = self.search([
('date', '>=', start_date),
('date', '<=', end_date)
])
 return sum(rec.amount for rec in records) 