from odoo import models, fields, api


class GiBrain(models.Model):
    _name = 'gi.brain.article'
    _description = 'Gi-Brain Article'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Name', required=True)
    body = fields.Html(string='Body')
    visibility = fields.Selection([
        ('public', 'Public'),
        ('public_read_only', 'Public Read Only'),
        ('private', 'Private'),
    ], string='Visibility', default='public')
    member_ids = fields.One2many(
        'gi.brain.members', 'article_id', string='Members')

    parent_id = fields.Many2one('gi.brain.article', string='Parent Article')
    children_ids = fields.One2many(
        'gi.brain.article', 'parent_id', string='Children')
    sequence = fields.Integer(string='Sequence', default=10)
