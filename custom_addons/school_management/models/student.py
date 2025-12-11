from odoo import models, fields, api


class Student(models.Model):
 _name = 'school.student'
 _description = 'Student'


name = fields.Char(string='Student Name', required=True)
age = fields.Integer(string='Age')
school_id = fields.Many2one(
comodel_name='school.school',
string='School',
ondelete='cascade'
)
# Note: This 'score' field is a generic score field. If you need per-exam scores,
# consider creating a dedicated model (e.g. school.exam.score) linking student-exam-score.
score = fields.Float(string='Score')


@api.model
def create_student(self, vals):
 return self.create(vals)


def update_student(self, vals):
 return self.write(vals)