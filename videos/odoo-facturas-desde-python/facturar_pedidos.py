# -*- coding: utf-8 -*-
"""Convierte los pedidos confirmados en facturas y las deja publicadas.

Odoo numera, calcula bases e IVA y guarda el asiento contable: aquí no se suma nada.

    odoo shell -d negocio < facturar_pedidos.py
"""
pedidos = env["sale.order"].search(
    [("state", "=", "sale"), ("invoice_status", "=", "to invoice")], order="id")
print(f"Pedidos pendientes de facturar: {len(pedidos)}")

for p in pedidos:
    factura = p._create_invoices()
    factura.action_post()
    print(f"{p.name} -> {factura.name} [{factura.state}]  "
          f"base {factura.amount_untaxed:>8.2f}  IVA {factura.amount_tax:>7.2f}  "
          f"total {factura.amount_total:>8.2f} EUR")

env.cr.commit()

total = sum(f.amount_total for f in env["account.move"].search(
    [("move_type", "=", "out_invoice"), ("state", "=", "posted")]))
print(f"Facturado y publicado: {total:.2f} EUR")
