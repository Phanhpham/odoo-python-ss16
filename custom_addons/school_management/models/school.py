from odoo import models, fields, api


class School(models.Model):
 _name = 'school.school'
 _description = 'School'


name = fields.Char(string='School Name', required=True)
location = fields.Char(string='Location')
start_date = fields.Date(string='Start Date')


student_ids = fields.One2many(
comodel_name='school.student',
inverse_name='school_id',
string='Students'
)


exam_ids = fields.One2many(
comodel_name='school.exam',
inverse_name='school_id',
string='Exams'
)


@api.model
def create_school(self, vals):
 return self.create(vals)


def update_school(self, vals):
 return self.write(vals)