#!/usr/bin/env bash
# Prueba real de este material — @lytohlgIA
# ---------------------------------------------------------------------------
# Es la prueba que se hizo antes de publicar el vídeo:
#   1) construye el entorno que describe entorno/Dockerfile (versiones fijadas)
#   2) ejecuta la demo en un contenedor limpio, SIN privilegios y con la carpeta
#      montada en SOLO LECTURA (el script trabaja sobre una copia en /opt/demo)
#   3) comprueba que la salida contiene la tabla y las cifras del vídeo
# Si esto termina sin errores, tu copia funciona.
# ---------------------------------------------------------------------------
set -euo pipefail

aqui="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
imagen="repro-paramiko-servidores:local"

echo "[1/2] Construyendo el entorno desde entorno/Dockerfile ..."
docker build -q -t "$imagen" "$aqui/entorno"

echo "[2/2] Ejecutando la demo en un contenedor limpio ..."
salida="$(docker run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp \
  -v "$aqui:/origen:ro" "$imagen" \
  bash -c 'cp -r /origen /tmp/paquete && cd /tmp/paquete && bash demo.sh' 2>&1)"
printf '%s\n' "$salida"

echo "--- comprobaciones ---"
echo "$salida" | grep -q "paramiko 3.5.1"      || { echo "FALLO: no se ve la versión de paramiko"; exit 1; }
echo "$salida" | grep -q "3/5 responden"       || { echo "FALLO: la tabla no dice 3/5 responden"; exit 1; }
echo "$salida" | grep -q "nadie escucha"       || { echo "FALLO: no aparece la causa del puerto cerrado"; exit 1; }
echo "$salida" | grep -q "no esta autorizada" || { echo "FALLO: no aparece la clave no autorizada"; exit 1; }
echo "$salida" | grep -q "codigo de salida: 1" || { echo "FALLO: el código de salida no es 1"; exit 1; }
echo
echo "TODO OK: la demo se reproduce y dice lo mismo que el vídeo."
