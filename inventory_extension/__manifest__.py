# -*- coding: utf-8 -*-
{
    'name': 'Inventory Extension',
    'version': '16.0.1.0.0',
    'summary': 'Adds purchase order details to inventory receipts.',
    'description': """
        Extends the stock picking form to display the related purchase order's 
        unit price and invoice status on the move lines.
    """,
    'author': 'DPS-2025',
    'category': 'Inventory/Inventory',
    'depends': [
        'stock', 
        'purchase_stock',
        'sale_stock'
    ],
    'data': [
        'views/stock_picking_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}