#!/usr/bin/env bash
# Demo del vídeo «Tu CSV de 12.000 filas, consultado con SQL: sqlite-utils» — @lytohlgIA
# Ejecuta los mismos comandos que se ven en pantalla, en el mismo orden.
set -euo pipefail
cd "$(dirname "$0")"

paso() { printf '\n\033[1m%s\033[0m\n' "$*"; }

paso "[0] los datos (sintéticos, semilla fija)"
python3 scripts/00_datos.py

paso "[1] qué hay en el CSV: filas y tres de ellas"
wc -l ventas.csv
head -n 4 ventas.csv

paso "[2] un comando: CSV -> tabla en ventas.db"
rm -f ventas.db
sqlite-utils insert ventas.db ventas ventas.csv --csv
sqlite-utils query ventas.db "select count(*) as filas from ventas"

paso "[3] el esquema: qué tipos ha inferido"
sqlite-utils schema ventas.db ventas

paso "[4] las preguntas que se hacen de verdad"
sqlite-utils query ventas.db "select substr(fecha,1,7) m, sum(unidades*precio) t from ventas group by m limit 3"
sqlite-utils query ventas.db "select producto, sum(unidades) u from ventas group by 1 order by 2 desc limit 3"

paso "[5] cruzar dos CSV sin crear base de datos"
sqlite-utils memory ventas.csv clientes.csv "select ciudad, sum(unidades*precio) t from ventas join clientes using(cliente_id) group by 1 order by 2 desc limit 3"

paso "[6] buscar texto dentro de la tabla"
sqlite-utils enable-fts ventas.db ventas producto
sqlite-utils search ventas.db ventas Monitor --limit 2

paso "[7] por qué un índice cambia el plan de la consulta"
sqlite-utils query ventas.db "drop index if exists idx_ventas_producto"
sqlite-utils query ventas.db "explain query plan select * from ventas where producto='Monitor'"
sqlite-utils create-index ventas.db ventas producto
sqlite-utils query ventas.db "explain query plan select * from ventas where producto='Monitor'"

paso "[8] el límite: 007 entra como 7 (inferencia de tipos)"
sqlite-utils query ventas.db "select codigo from ventas where id=11"
rm -f ventas_ok.db
sqlite-utils insert ventas_ok.db ventas ventas.csv --csv --type codigo text
sqlite-utils query ventas_ok.db "select codigo from ventas where id=11"

paso "[resumen]"
ls -lh ventas.db ventas.csv | awk '{print "  " $9, $5}'
