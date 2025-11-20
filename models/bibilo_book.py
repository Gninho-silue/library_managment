from odoo import models, fields, api
from datetime import date


class BiblioBook(models.Model):
    _name = 'biblio.book'
    _description = "Book Management"
    _inherit = ['mail.thread', 'mail.activity.mixin']

    short_name = fields.Char('Short Title', required=True)
    name = fields.Char('Title', required=True)
    date_release = fields.Date('Release Date')
    date_updated = fields.Date('Updated Date')
    active = fields.Boolean(default=True)
    author_ids = fields.Many2many('res.partner', string='Authors')
    publisher_id = fields.Many2one('res.partner', string='Publisher')
    state = fields.Selection([('available', 'Available'),
                              ('borrowed', 'Borrowed'),
                              ('lost', 'Lost')], 'State',
                             default="available")
    cost_price = fields.Float('Book Cost')
    currency_id = fields.Many2one('res.currency', string='Currency')
    retail_price = fields.Monetary('Retail Price')
    description = fields.Html('Description')
    cover = fields.Binary('Book Cover')
    out_of_print = fields.Boolean('Out of Print?')
    pages = fields.Integer('Number of Pages')
    reader_rating = fields.Float('Reader Average Rating', digits=(14, 4))
    nbr_jours = fields.Integer(
        compute='_compute_nbr_jours',
        string='Nombre de jours depuis la date de sortie',
        store=True
    )

    @api.depends('date_release', 'date_updated')
    def _compute_nbr_jours(self):
        for rec in self:
            if rec.date_release and rec.date_updated:
                delta = rec.date_updated - rec.date_release
                rec.nbr_jours = delta.days
            else:
                rec.nbr_jours = 0

    def get_author_names(self):
        """Helper method to get author names as string"""
        self.ensure_one()
        return ', '.join(self.author_ids.mapped('name')) if self.author_ids else 'No authors'


