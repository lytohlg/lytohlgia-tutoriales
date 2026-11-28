# -*- coding: utf-8 -*-
"""Mete en Odoo los pedidos que llegan en datos/pedidos.csv, con el ORM.

No se escribe SQL ni se teclea nada en la interfaz: se usan los modelos del ERP
(product.product, res.partner, sale.order, sale.order.line) y Odoo calcula
bases, IVA y totales.

Se ejecuta DENTRO del ERP, no con python a secas:
    odoo shell -d negocio < cargar_pedidos.py
"""
import csv
from collections import OrderedDict

RUTA = "datos/pedidos.csv"

# 1. El IVA que ya tiene el ERP.
iva = env["account.tax"].search(
    [("type_tax_use", "=", "sale"), ("amount", "=", 21.0)], limit=1)
if not iva:
    raise SystemExit("No hay IVA de venta al 21% en la base: falta el plan contable")
print(f"Impuesto aplicado: {iva.name} ({iva.amount:g} %)")


# 2. El catálogo: cada producto del CSV se busca por nombre y se crea si es nuevo.
def producto(nombre, precio):
    encontrado = env["product.product"].search([("name", "=", nombre)], limit=1)
    if not encontrado:
        encontrado = env["product.product"].create({
            "name": nombre,
            "type": "consu",
            "list_price": precio,
        })
        print(f"Producto nuevo: {encontrado.display_name}")
    return encontrado


# 3. Las filas del CSV: cada fila es UNA línea de pedido.
with open(RUTA, newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))
print(f"Líneas leídas del CSV: {len(filas)}")

# 4. Un pedido por cliente; el cliente se busca por email y se crea si no existe.
pedidos = OrderedDict()
for fila in filas:
    email = fila["email"].strip()
    cliente = env["res.partner"].search([("email", "=", email)], limit=1)
    if not cliente:
        cliente = env["res.partner"].create({
            "name": fila["cliente"].strip(),
            "email": email,
            "customer_rank": 1,
        })
        print(f"Cliente nuevo: {cliente.name} (#{cliente.id})")
    if email not in pedidos:
        pedidos[email] = env["sale.order"].create({"partner_id": cliente.id})
    env["sale.order.line"].create({
        "order_id": pedidos[email].id,
        "product_id": producto(fila["producto"].strip(),
                               float(fila["precio"])).id,
        "product_uom_qty": float(fila["cantidad"]),
        "price_unit": float(fila["precio"]),
        "tax_ids": [(6, 0, iva.ids)],
    })

# 5. Se confirman los pedidos: Odoo congela líneas y calcula importes.
for pedido in pedidos.values():
    pedido.action_confirm()

env.cr.commit()

# 6. Lo que ha quedado guardado (lo calcula el ERP, no este script).
print("")
for pedido in pedidos.values():
    print(f"{pedido.name:<8} {pedido.partner_id.name:<22} "
          f"base {pedido.amount_untaxed:>8.2f} + IVA {pedido.amount_tax:>7.2f} "
          f"= {pedido.amount_total:>8.2f} EUR")
total = sum(p.amount_total for p in pedidos.values())
lineas = sum(len(p.order_line) for p in pedidos.values())
print(f"TOTAL: {total:.2f} EUR en {len(pedidos)} pedidos y {lineas} líneas")
