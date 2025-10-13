# -*- coding: utf-8 -*-
# from odoo import http


# class GiBrain(http.Controller):
#     @http.route('/gi_brain/gi_brain', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gi_brain/gi_brain/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gi_brain.listing', {
#             'root': '/gi_brain/gi_brain',
#             'objects': http.request.env['gi_brain.gi_brain'].search([]),
#         })

#     @http.route('/gi_brain/gi_brain/objects/<model("gi_brain.gi_brain"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gi_brain.object', {
#             'object': obj
#         })

