from odoo import models, fields


class EstateProperty(models.Model):
 _name = 'estate.property'
 _description = 'Estate Property'


name = fields.Char(string='Property Name', required=True)
price = fields.Float(string='Price', required=True)


customer_id = fields.Many2one(
comodel_name='estate.customer',
string='Customer',
ondelete='set null'
)  