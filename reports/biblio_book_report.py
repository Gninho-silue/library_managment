# -*- coding: utf-8 -*-

from odoo import models, fields, api


class BiblioBookReport(models.AbstractModel):
    _name = 'report.biblio.biblio_book_report_template'
    _description = 'Biblio Book Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        docs = self.env['biblio.book'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'biblio.book',
            'docs': docs,
            'data': data,
        }

