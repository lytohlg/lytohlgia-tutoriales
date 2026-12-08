#!/usr/bin/env bash
# Prueba real de este material — @lytohlgIA
# ---------------------------------------------------------------------------
# Es exactamente la prueba que se hizo ANTES de publicar el vídeo:
#   1) construye el entorno que describe entorno/Dockerfile
#   2) ejecuta la demo en un contenedor limpio, sin privilegios, con la carpeta
#      montada en SOLO LECTURA (no puede tocar el original) y trabajo en /tmp
#   3) comprueba que la salida contiene los hitos del vídeo
# Si esto termina sin errores, tu copia funciona.
# ---------------------------------------------------------------------------
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
IMAGEN="repro-sqlite-utils-csv:local"

echo "[1/3] Construyendo el entorno desde entorno/Dockerfile ..."
docker build -q -t "$IMAGEN" -f "$AQUI/entorno/Dockerfile" "$AQUI"

echo "[2/3] Ejecutando la demo en un contenedor limpio ..."
SALIDA="$(docker run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp \
  -v "$AQUI:/trabajo:ro" "$IMAGEN" \
  bash -lc 'set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh')"

echo "[3/3] Comprobando la salida ..."
fallos=0
comprobar() {
  if printf '%s' "$SALIDA" | grep -q -- "$1"; then
    echo "  ok    $2"
  else
    echo "  FALLO $2  (no aparece: $1)"
    fallos=$((fallos + 1))
  fi
}
comprobar "12001 ventas.csv"                 "el CSV tiene 12.001 líneas (12.000 + cabecera)"
comprobar "CREATE TABLE"                     "el esquema se ha creado"
comprobar "SCAN ventas"                      "el plan inicial recorre la tabla entera"
comprobar "USING INDEX idx_ventas_producto"  "el índice cambia el plan"
comprobar '"codigo": "007"'                  "el código con ceros se conserva con --type codigo text"

if [ "$fallos" -ne 0 ]; then
  echo
  echo "✘ Prueba fallida: $fallos comprobación(es)."
  exit 1
fi

echo
echo "✔ Prueba terminada sin errores: 5 de 5 comprobaciones."
