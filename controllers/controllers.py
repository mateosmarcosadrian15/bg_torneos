# -*- coding: utf-8 -*-
# from odoo import http


# class BgTorneos(http.Controller):
#     @http.route('/bg_torneos/bg_torneos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/bg_torneos/bg_torneos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('bg_torneos.listing', {
#             'root': '/bg_torneos/bg_torneos',
#             'objects': http.request.env['bg_torneos.bg_torneos'].search([]),
#         })

#     @http.route('/bg_torneos/bg_torneos/objects/<model("bg_torneos.bg_torneos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('bg_torneos.object', {
#             'object': obj
#         })

