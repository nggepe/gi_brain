# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class gi_brain(models.Model):
#     _name = 'gi_brain.gi_brain'
#     _description = 'gi_brain.gi_brain'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

