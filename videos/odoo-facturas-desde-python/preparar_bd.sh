#!/usr/bin/env bash
# Deja la máquina lista para la demo: un PostgreSQL vacío y una base de Odoo
# con el ERP de ventas y la contabilidad española ya instalados.
#
# Es idempotente: si ya está preparado, no vuelve a hacerlo.
set -euo pipefail

PGBIN="$(ls -d /usr/lib/postgresql/*/bin | head -1)"
export PATH="$PGBIN:$PATH"
export PGDATA="${PGDATA:-/tmp/pgdata}"
export PGPORT=55432   # puerto propio: 5432 puede estar ocupado en la máquina

# Conexión que usan Odoo y psql en toda la demo.
CONEXION="--db_host=127.0.0.1 --db_port=$PGPORT --db_user=odoo --db_password=odoo"
DATOS="--data-dir=/tmp/odoo-data"

# 1. El motor de base de datos (datos en /tmp: esta máquina es de pruebas).
mkdir -p /tmp/pgsock /tmp/odoo-data
if [ ! -s "$PGDATA/PG_VERSION" ]; then
    initdb -D "$PGDATA" -U postgres --auth=trust --encoding=UTF8 --locale=C.UTF-8 \
        > /tmp/initdb.log 2>&1
fi
pg_ctl -D "$PGDATA" -o "-c listen_addresses=127.0.0.1 -p $PGPORT -c unix_socket_directories=/tmp/pgsock" \
       -l /tmp/postgres.log start > /dev/null 2>&1 || true
sleep 2

# 2. El usuario con el que se conecta Odoo.
psql -h 127.0.0.1 -p "$PGPORT" -U postgres -d postgres -q -f sql/crear_rol.sql

# 3. La base de datos del ERP, con ventas y plan contable español.
YA_ESTA="$(psql -h 127.0.0.1 -p "$PGPORT" -U postgres -d postgres -At \
              -f sql/listar_bases.sql | grep -cx negocio || true)"
if [ "$YA_ESTA" -eq 0 ]; then
    echo "Creando la base de Odoo (la primera vez tarda un par de minutos)..."
    odoo -d negocio $CONEXION $DATOS \
         --init=sale,l10n_es --without-demo --stop-after-init --no-http \
         --log-level=warn
    # La empresa necesita su plan contable para calcular IVA y numerar facturas.
    odoo shell -d negocio $CONEXION $DATOS --no-http --log-level=error \
         < preparar_empresa.py
fi

echo "Base 'negocio' lista en 127.0.0.1:$PGPORT"
