#!/usr/bin/env bash
# Demo del vídeo «Deja de escribir SQL a mano con SQLAlchemy» — @lytohlgIA
# Reglas: rutas RELATIVAS, valores en variables de entorno, nada hardcodeado.
# Los nombres y ciudades de los clientes son de EJEMPLO, inventados.
set -euo pipefail

echo "== 1. El SQL escrito a mano, y lo que pasa con un apellido con apóstrofo =="
python3 sql_a_mano.py

echo
echo "== 2. El CREATE TABLE que SQLAlchemy compila desde las clases =="
python3 preparar.py
python3 ver_sql.py

echo
echo "== 3. Las tablas como clases de Python, y las consultas sin escribir SQL =="
python3 con_orm.py

echo
echo "== 4. Los dos casos que rompían antes: el apóstrofo y el intento de inyección =="
python3 preparar.py
python3 seguro.py

echo
echo "== 5. La relación entre clientes y pedidos: los totales, sumados por la base =="
python3 preparar.py
python3 relacion.py

echo
echo "== 6. Cuántas consultas viajan de verdad: carga perezosa frente a selectinload =="
python3 preparar.py
python3 n_mas_uno.py

echo
echo "== 7. Una transacción: si el cobro falla, el pedido no queda a medias =="
python3 preparar.py
python3 transaccion.py

echo
echo "== 8. Cambiar un valor: el UPDATE lo escribe la librería =="
python3 preparar.py
python3 actualizar.py

echo
echo "== 9. Seguir escribiendo SQL con text(): el valor viaja como parámetro =="
python3 preparar.py
python3 sql_suelto.py

echo
echo "== 10. El límite: añadir una columna NO se hace con create_all (eso es una migración) =="
python3 preparar.py
python3 limite.py

echo
echo "== 11. Lo que ha quedado en disco: un solo fichero SQLite =="
ls -lh tienda.db
python3 ver_version.py

echo
echo "== listo: las tablas y las consultas viven en Python, y los valores viajan aparte del SQL =="
