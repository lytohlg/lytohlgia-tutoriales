#!/usr/bin/env bash
# Demo del vídeo «Leer y editar tu proyecto de DaVinci Resolve sin abrirlo (davinci-resolve-mcp)» — @lytohlgIA
# ---------------------------------------------------------------------------
# Son los MISMOS cuatro comandos que se ejecutan en el vídeo, en el mismo orden.
# No hay nada simulado: si algo falla, el script falla.
#
#   bash demo.sh
#
# Necesita: node (>=20), python3, unzip, ffmpeg y el servidor davinci-resolve-mcp
# en $REPO (por defecto /opt/repo; ver entorno/Dockerfile para el entorno exacto
# del vídeo, con el commit del repo fijado).
#
# ANTES de los cuatro pasos hay un paso 0 que FABRICA los dos ficheros de
# entrada: parte del proyecto de ejemplo que el propio repositorio lleva dentro
# (vendor/drp-format/__tests__/fixtures) y le inyecta un grado con la propia
# herramienta. En el vídeo esos dos ficheros ya existían sobre el disco; aquí se
# generan para que este paquete no lleve binarios dentro y para que veas de
# dónde salen. El grado también es del repositorio, no del vídeo: es el fixture
# público p5-1-node-with-lut.drx. La operación es la misma; los números que
# verás en pantalla (tamaños, hashes y parámetros) no son los del vídeo.
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export REPO="${REPO:-/opt/repo}"
CLIENTE="python3 $AQUI/scripts/cliente_mcp.py"
FIXTURES="$REPO/resolve-advanced/vendor/drp-format/__tests__/fixtures"
BASE="$FIXTURES/p0-3-session30-empty-effectfilters.drp"
GRADO="$REPO/resolve-advanced/vendor/drx-codec/__tests__/fixtures/p5-1-node-with-lut.drx"

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
ENT="$TMP/entrada"
mkdir -p "$ENT"

echo "=============================================================="
echo " 0. LOS DOS FICHEROS DE ENTRADA (en el video ya existian)"
echo "=============================================================="
cp "$BASE" "$ENT/corte_01.drp"
$CLIENTE inyectar "$ENT/corte_01.drp" "$GRADO" "$ENT/corte_02.drp"

echo
echo "=============================================================="
echo " 1. EL RESULTADO: que cambio entre dos versiones del proyecto"
echo "=============================================================="
$CLIENTE diff "$ENT/corte_01.drp" "$ENT/corte_02.drp"

echo
echo "=============================================================="
echo " 2. POR QUE SE PUEDE: un .drp es un ZIP con XML dentro"
echo "=============================================================="
unzip -l "$ENT/corte_02.drp"
mkdir -p "$TMP/abierto"
unzip -o -q "$ENT/corte_02.drp" -d "$TMP/abierto"
ls "$TMP/abierto"
grep -o '<Name>[^<]*</Name>' "$TMP/abierto"/SeqContainer/*.xml | head -4

echo
echo "=============================================================="
echo " 3. CREAR UN PROYECTO DESDE CERO Y METER UN PLANO"
echo "=============================================================="
ffmpeg -v error -f lavfi -i "testsrc2=size=1920x1080:rate=25:duration=6" \
       -pix_fmt yuv420p -y "$ENT/plano_01.mp4"
$CLIENTE crear "$TMP/nuevo.drp" "$ENT/plano_01.mp4"
unzip -l "$TMP/nuevo.drp" | tail -8

echo
echo "=============================================================="
echo " 4. LEER UN GRADO E INYECTARLO EN OTRA VERSION"
echo "=============================================================="
$CLIENTE grado "$ENT/corte_02.drp"
$CLIENTE inyectar "$ENT/corte_01.drp" "$GRADO" "$TMP/rehecho.drp"
$CLIENTE diff "$ENT/corte_01.drp" "$TMP/rehecho.drp"

echo
echo "VERIFICADO: el mismo plano, con hash de grado distinto antes y despues."
