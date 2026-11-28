# -*- coding: utf-8 -*-
"""Comprueba, leyendo la base de datos, que los pedidos están DENTRO del ERP.

Dos lecturas distintas para que no quede duda:
  1. por el ORM (sale.order), que es lo que usa Odoo;
  2. por SQL directo sobre las tablas, que es lo que hay en PostgreSQL.

    odoo shell -d negocio < ver_pedidos.py
"""
pedidos = env["sale.order"].search([], order="id")

print(f"Pedidos en la base: {len(pedidos)}")
print("")
print(f"{'pedido':<8} {'cliente':<18} {'estado':<8} {'base':>9} {'IVA':>8} {'total':>9}")
base = iva = total = 0.0
for p in pedidos:
    base += p.amount_untaxed
    iva += p.amount_tax
    total += p.amount_total
    print(f"{p.name:<8} {p.partner_id.name:<18} {p.state:<8} "
          f"{p.amount_untaxed:>9.2f} {p.amount_tax:>8.2f} {p.amount_total:>9.2f}")
print(f"{'SUMA':<8} {'':<18} {'':<8} {base:>9.2f} {iva:>8.2f} {total:>9.2f}")

print("")
print("Las líneas, tal como las guardó el ERP:")
for p in pedidos:
    for l in p.order_line:
        print(f"  {p.name} · {l.product_uom_qty:>6.0f} x {l.price_unit:>6.2f} "
              f"= {l.price_subtotal:>8.2f} · {l.name}")

# 2. La misma información, pero preguntándole a PostgreSQL.
env.cr.execute("""
    SELECT so.name, rp.name, so.state, so.amount_total
      FROM sale_order so
      JOIN res_partner rp ON rp.id = so.partner_id
     ORDER BY so.id
""")
print("")
print("SQL directo (PostgreSQL):")
for nombre, cliente, estado, importe in env.cr.fetchall():
    print(f"  sale_order {nombre} | {cliente} | {estado} | {importe:.2f}")

# 3. Y las facturas: los pedidos confirmados se pueden facturar.
print("")
facturas = env["account.move"].search([("move_type", "=", "out_invoice")], order="id")
print(f"Facturas de venta emitidas: {len(facturas)}")
for f in facturas:
    print(f"  {f.name} | {f.partner_id.name} | {f.state} | {f.amount_total:.2f} EUR")
