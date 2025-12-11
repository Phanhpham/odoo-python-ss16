from odoo import models, fields, api


class Exam(models.Model):
    _name = 'school.exam'
    _description = 'Exam'

    exam_date = fields.Date(string='Exam Date')
    subject = fields.Char(string='Subject')

    school_id = fields.Many2one(
        comodel_name='school.school',
        string='School',
        ondelete='cascade'
    )

    student_ids = fields.Many2many(
        comodel_name='school.student',
        relation='school_exam_student_rel',
        column1='exam_id',
        column2='student_id',
        string='Students'
    )

    average_score = fields.Float(
        string='Average Score',
        compute='_compute_average_score',
        store=True
    )

    # ---------------------------------------------
    # Compute: Tính điểm trung bình
    # ---------------------------------------------
    @api.depends('student_ids', 'student_ids.score')
    def _compute_average_score(self):
        for rec in self:
            students = rec.student_ids
            if not students:
                rec.average_score = 0.0
            else:
                total = sum(student.score or 0.0 for student in students)
                rec.average_score = total / len(students)

    # ---------------------------------------------
    # CRUD
    # ---------------------------------------------
    @api.model
    def create_exam(self, vals):
        return self.create(vals)

    def update_exam(self, vals):
        return self.write(vals)

    # ---------------------------------------------
    # Tính điểm trung bình trong khoảng ngày
    # ---------------------------------------------
    def compute_average_for_period(self, start_date, end_date):
        exams = self.search([
            ('exam_date', '>=', start_date),
            ('exam_date', '<=', end_date)
        ])

        result = {}
        for ex in exams:
            result[ex.id] = ex.average_score

        return result
