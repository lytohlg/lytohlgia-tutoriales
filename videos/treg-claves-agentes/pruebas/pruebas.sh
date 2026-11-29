#!/usr/bin/env bash
# Repite lo mismo que se ve en el vídeo y comprueba que el resultado aparece.
# Si algo no cuadra, sale con código 1 y dice qué no encontró.
set -uo pipefail
cd "$(dirname "$0")/.."

SALIDA="$(bash demo.sh 2>&1)"
RC=$?
echo "$SALIDA" | tail -12

fallos=0
comprobar() {
  if echo "$SALIDA" | grep -q -- "$1"; then
    echo "OK   aparece: $1"
  else
    echo "FALLA no aparece: $1"
    fallos=$((fallos+1))
  fi
}

comprobar "PRE-clave-falsa-123456-POST"   # la clave llega inyectada al upstream
comprobar "gAAAAA"                        # en la base está cifrada, no en claro
comprobar "valid token"                   # un token inválido se rechaza

if [ "$RC" -ne 0 ]; then
  echo "FALLA la demo terminó con código $RC"
  fallos=$((fallos+1))
fi

if [ "$fallos" -eq 0 ]; then
  echo "TODO OK"
  exit 0
fi
echo "HAY $fallos FALLO(S)"
exit 1
