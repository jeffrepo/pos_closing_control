# -*- coding: utf-8 -*-
{
    'name': "Pos closing control",

    'summary': """ Pos closing control """,

    'description': """
        Cierre ciego
    """,

    'author': "JS",
    'website': "",

    'category': 'Sales/Point of Sale',
    'version': '1.01',

    'depends': ['point_of_sale','pos_hr'],

    'data': [

    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'pos_closing_control/static/src/overrides/pos_close_popup/close_pos_popup.xml',
        ],
    },
    'license': 'LGPL-3',
}

