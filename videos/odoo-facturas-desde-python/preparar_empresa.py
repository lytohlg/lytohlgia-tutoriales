# -*- coding: utf-8 -*-
"""Deja la empresa de pruebas con el plan contable español y su IVA.

Se ejecuta una sola vez, al preparar la máquina:
    odoo shell -d negocio < preparar_empresa.py
"""
empresa = env.company
espana = env["res.country"].search([("code", "=", "ES")], limit=1)
if empresa.country_id != espana:
    empresa.write({"name": "Panadería de pruebas, S.L.", "country_id": espana.id})
print(f"Empresa: {empresa.name} | plan contable: {empresa.chart_template or '(ninguno)'}")

FILTRO_IVA = [("type_tax_use", "=", "sale"), ("amount", "=", 21.0),
              ("company_id", "=", empresa.id)]

iva = env["account.tax"].search(FILTRO_IVA, limit=1)
if not iva:
    try:
        env["account.chart.template"].try_loading("es", empresa, install_demo=False,
                                                  force_create=True)
    except Exception as error:  # el plan ya existía: se sigue con lo que haya
        print(f"No se pudo cargar el plan español ({error})")
    iva = env["account.tax"].search(FILTRO_IVA, limit=1)
if not iva:
    # Último recurso: el impuesto se crea a mano, con el mismo 21% de siempre.
    iva = env["account.tax"].create({
        "name": "IVA 21% (ventas)",
        "amount": 21.0,
        "amount_type": "percent",
        "type_tax_use": "sale",
        "company_id": empresa.id,
    })
    print("Impuesto IVA 21% creado a mano")

env.cr.commit()
print(f"IVA de venta al 21%: {iva.name}")
print(f"Plan contable final: {empresa.chart_template}")
