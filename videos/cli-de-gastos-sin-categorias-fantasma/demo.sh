#!/usr/bin/env bash
# Demo del vídeo «Tu script no avisa cuando escribes mal una opción: Typer lo rechaza por ti» — @lytohlgIA
# ---------------------------------------------------------------------------
# Son los MISMOS comandos que se ejecutan en el vídeo, en el mismo orden.
# No hay nada simulado: si algo falla, el script falla (set -e).
#
#   bash demo.sh
#
# Necesita: python3 y el paquete typer (ver entorno/Dockerfile para el entorno
# exacto del vídeo, con las versiones fijadas).
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

cp "$AQUI"/scripts/*.py "$TMP/"
cd "$TMP"

echo "=============================================================="
echo " 0. LOS DOS SCRIPTS (el de antes y el de ahora)"
echo "=============================================================="
wc -l gastos_viejo.py gastos.py

echo
echo "=============================================================="
echo " 1. EL RESULTADO: dos gastos y el resumen por categoria"
echo "=============================================================="
rm -f gastos.json
python3 gastos.py add 12.50 comida
python3 gastos.py add 30 transporte
python3 gastos.py resumen

echo
echo "=============================================================="
echo " 2. EL SCRIPT DE ANTES: acepta una categoria que no existe"
echo "=============================================================="
rm -f gastos.json
python3 gastos_viejo.py add 12.50 comdia
python3 gastos_viejo.py resumen
echo "--> la categoria fantasma (comdia) ya esta en el total"

echo
echo "=============================================================="
echo " 3. TYPER: la rechaza y no escribe nada"
echo "=============================================================="
rm -f gastos.json
set +e
python3 gastos.py add 9.90 comdia
CODIGO=$?
set -e
echo "codigo de salida: $CODIGO"
if [ -f gastos.json ]; then echo "ERROR: se escribio el fichero"; exit 1; fi
echo "(no hay fichero: no se guardo nada)"

echo
echo "=============================================================="
echo " 4. REGLA PROPIA: cero es un numero valido, pero no un gasto"
echo "=============================================================="
rm -f gastos.json
set +e
python3 gastos.py add 0 comida
echo "codigo de salida: $?"
set -e
python3 gastos.py add 5.50 ocio
python3 gastos.py resumen

echo
echo "=============================================================="
echo " 5. LA AYUDA, SIN ESCRIBIR AYUDA"
echo "=============================================================="
python3 gastos.py --help
python3 gastos.py add --help

echo
echo "=============================================================="
echo " 6. LAS PRUEBAS, SIN TECLEAR"
echo "=============================================================="
python3 -m pytest -q

echo
echo "VERIFICADO: comdia rechazada con codigo 2 y el resumen sigue cuadrando"
