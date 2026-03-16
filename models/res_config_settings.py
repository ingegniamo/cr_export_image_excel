# -*- coding: utf-8 -*-
# Part of Creyox Technologies

from odoo import models, fields, api

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    allow_user_to_export_image = fields.Boolean("Allow users to export image data in XLS/XLSX files")

    @api.model
    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        res['allow_user_to_export_image'] = self.env['ir.config_parameter'].sudo().get_param('cr_export_image_excel.allow_user_to_export_image')
        return res

    @api.model
    def set_values(self):
        self.env['ir.config_parameter'].sudo().set_param('cr_export_image_excel.allow_user_to_export_image', self.allow_user_to_export_image)
        super(ResConfigSettings, self).set_values()