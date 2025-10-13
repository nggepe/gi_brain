# -*- coding: utf-8 -*-
{
    'name': "Gi-Brain",

    'summary': "It is a module to help you to manage documentation in your company",

    'description': """This is a module to help you to manage documentation in your company. Store your docs as odoo text editor as you want.
    """,

    'author': "Gilang Pratama",
    'website': "https://www.gepcode.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Productivity',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'web', 'mail'],
     "application": True,

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

