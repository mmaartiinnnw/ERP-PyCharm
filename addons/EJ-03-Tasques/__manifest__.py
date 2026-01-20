# -*- coding: utf-8 -*-
{
    'name': 'Gestió Institut',
    'version': '1.0',
    'summary': 'Gestió de cicles, mòduls, alumnes i professors',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/instituto_views.xml',
    ],
    'installable': True,
    'application': True,
}