# -*- coding: utf-8 -*-

{
    'name': 'Biblio',
    'version': '17.0.1.0.0',
    'category': 'Tools',
    'author': 'Silue',
    'website': '',
    'license': 'LGPL-3',
    'depends': ['base', 'mail', 'web'],
    'data': [
        'security/biblio_security.xml',
        'security/ir.model.access.csv',
        'reports/biblio_book_report.xml',
        'views/biblio_book.views.xml',
    ],
    'demo': [
        'demo/biblio_demo_data.xml',
    ]
}
