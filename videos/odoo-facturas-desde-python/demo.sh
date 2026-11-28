#!/usr/bin/env bash
# Demo del paquete: una panadería manda sus pedidos en un CSV y acaban dentro del
# ERP, con sus totales y sus facturas, sin teclear nada a mano.
#
#   bash demo.sh
#
# Todo se ejecuta en ESTA máquina (no hay servicios externos ni datos personales).
set -euo pipefail
cd "$(dirname "$0")"

# 0. La máquina de pruebas: PostgreSQL + base de Odoo con ventas y contabilidad ES.
echo "== 0. Preparando la máquina (PostgreSQL + base de Odoo) =="
bash preparar_bd.sh

ODOO="odoo shell -d negocio --db_host=127.0.0.1 --db_port=55432 --db_user=odoo --db_password=odoo --data-dir=/tmp/odoo-data --no-http --log-level=error"

echo ""
echo "== 1. Lo que llega: el CSV de pedidos =="
cat datos/pedidos.csv

echo ""
echo "== 2. El programa que los mete en el ERP =="
cat cargar_pedidos.py

echo ""
echo "== 3. Se ejecuta DENTRO del ERP =="
$ODOO < cargar_pedidos.py

echo ""
echo "== 4. Comprobación: leer la base de datos =="
$ODOO < ver_pedidos.py

echo ""
echo "== 5. De pedido a factura publicada =="
$ODOO < facturar_pedidos.py
