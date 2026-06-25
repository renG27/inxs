# -*- coding: utf-8 -*-
from odoo import models, fields, api

class StockMove(models.Model):
    _inherit = 'stock.move'

    # GENERIC FIELD: Now holds the currency from either SO or PO.
    currency_id = fields.Many2one(
        'res.currency',
        string="Currency",
        compute='_compute_source_document_details',
        store=True
    )

    # GENERIC FIELD: Now holds the value from either SO or PO line.
    nilai_barang = fields.Float(
        string="Nilai Barang",
        compute='_compute_source_document_details',
        readonly=False,
        store=True
    )

    # GENERIC FIELD: Now holds the invoice/bill status from either SO or PO.
    source_invoice_status = fields.Selection(
        selection=[
            ('no', 'Nothing to Bill/Invoice'),
            ('to invoice', 'To Invoice/Bill'),
            ('invoiced', 'Fully Invoiced/Billed'),
        ],
        string="Billing Status", # A more generic label
        compute='_compute_source_document_details',
        store=True
    )

    @api.depends(
        'purchase_line_id.order_id.invoice_status', 'purchase_line_id.price_unit',
        'sale_line_id.order_id.invoice_status', 'sale_line_id.price_unit'
    )
    def _compute_source_document_details(self):
        for move in self:
            # Case 1: The move is from a Purchase Order (WH/IN)
            if move.purchase_line_id:
                order = move.purchase_line_id.order_id
                move.source_invoice_status = order.invoice_status
                move.currency_id = order.currency_id
                if not move.nilai_barang:
                    move.nilai_barang = move.purchase_line_id.price_unit
            # Case 2: The move is from a Sales Order (WH/OUT)
            elif move.sale_line_id:
                order = move.sale_line_id.order_id
                move.source_invoice_status = order.invoice_status
                move.currency_id = order.currency_id
                if not move.nilai_barang:
                    move.nilai_barang = move.sale_line_id.price_unit
            # Case 3: No source document
            else:
                move.source_invoice_status = False
                move.currency_id = False
                if not move.nilai_barang:
                    move.nilai_barang = 0.0