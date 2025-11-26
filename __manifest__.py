# -*- coding: utf-8 -*-
{
    'name': "bg_torneos",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
bg_torneos.
Este modulose especializa en creación de torneos, inscripciones/entradas y partidas del torneo.
Creado y probado por Hugo Ramírez, alumno de DAM.
    """,

    'author': "DAM65",
    'website': "https://www.mahou.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base','bg_juegos','bg_reseñas'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'reports/torneo_report.xml',
        'views/views.xml',
        'views/templates.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
    # only loaded in demonstration mode
    'demo': [
    ],
}

