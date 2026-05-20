from odoo import models, fields
from odoo.exceptions import ValidationError


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    meeting_count = fields.Integer(string='Meeting Count',compute='_compute_meeting_count')

    def write(self, vals):
        if not self.env.user.has_group('base.group_system'):
            meeting_count = self.env['calendar.event'].search_count([
                ('res_id', 'in', self.ids), ('stop', '<=', fields.Datetime.now())
            ])
            if 'stage_id' in vals:
                if vals['stage_id']==4:
                    if meeting_count <= 0:
                        raise ValidationError("you didnt attend any meeting ,first attend an meeting ")

        return super().write(vals)

    def _compute_meeting_count(self):
        meeting_counts = self.env['calendar.event'].search_count([
            ('res_id', 'in', self.ids), ('stop', '<=', fields.Datetime.now()),
        ])
        self.write({'meeting_count':meeting_counts})



