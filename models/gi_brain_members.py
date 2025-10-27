from odoo import models, fields, api


class GiBrainMembers(models.Model):
    _name = 'gi.brain.members'
    _description = 'Gi-Brain Members'

    article_id = fields.Many2one('gi.brain.article', string='Article')
    partner_id = fields.Many2one('res.partner', string='Partner')
    permission = fields.Selection([
        ('read', 'Read'),
        ('write', 'Write'),
        ('none', 'No Access'),
    ], string='Permission', default='read')
