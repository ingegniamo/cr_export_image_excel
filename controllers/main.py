# -*- coding: utf-8 -*-
# Part of Creyox Technologies

import io
import base64
from PIL import Image
from odoo.tools import pycompat
from odoo.http import request
from odoo.addons.web.controllers.export import ExcelExport, ExportXlsxWriter

class ExcelExport(ExcelExport):

    def from_data(self, fields, rows):
        with ExportXlsxWriter(fields, len(rows)) as xlsx_writer:
            for row_index, row in enumerate(rows):
                for cell_index, cell_value in enumerate(row):
                    if isinstance(cell_value, (list, tuple)):
                        cell_value = pycompat.to_text(cell_value)
                    if isinstance(cell_value, bytes) and request.env['ir.config_parameter'].sudo().get_param('cr_export_image_excel.allow_user_to_export_image'):
                        xlsx_writer.worksheet.set_row(row_index + 1, 80)

                        row_pixels = xlsx_writer.worksheet.default_row_pixels
                        total_image_height = row_pixels * 4

                        try:
                            im = Image.open(io.BytesIO(base64.b64decode(cell_value)))
                            image_width = im.width
                            image_height = im.height

                            png_buffer = io.BytesIO()
                            im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB').save(png_buffer, format='PNG')
                            png_buffer.seek(0)

                            x_scale = total_image_height / image_width
                            y_scale = total_image_height / image_height

                            xlsx_writer.worksheet.insert_image(row_index + 1, cell_index, 'myimage.png',
                                                               {'image_data': png_buffer,
                                                                'x_scale': x_scale,
                                                                'y_scale': y_scale})
                        except Exception:
                            xlsx_writer.write_cell(row_index + 1, cell_index, '')
                    else:
                        xlsx_writer.write_cell(row_index + 1, cell_index, cell_value)

        return xlsx_writer.value

