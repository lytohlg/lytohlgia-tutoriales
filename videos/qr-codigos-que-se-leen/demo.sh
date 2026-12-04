#!/usr/bin/env bash
# Demo del vídeo «Genera los QR de tu wifi y comprueba que se leen con python-qrcode» — @lytohlgIA
# Ejecuta los mismos scripts que se ven en pantalla, en el mismo orden.
# Los PNG salen en ./salida (no ensucian la raíz del paquete).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p salida
rm -f salida/*.png
cd salida

paso() { printf '\n\033[1m%s\033[0m\n' "$*"; }

paso "[1/5] el QR de un enlace: generar, ver en ASCII, decodificar con OpenCV"
python3 ../scripts/01_enlace.py

paso "[2/5] dos QR que no son una URL: wifi y tarjeta de contacto"
python3 ../scripts/02_formatos.py

paso "[3/5] 100 entradas de un evento, con su QR, y una muestra comprobada"
python3 ../scripts/03_lote.py

paso "[4/5] por qué un QR rayado sigue leyéndose: nivel de corrección H frente a L"
python3 ../scripts/04_danio.py

paso "[5/5] límites medidos: capacidad, desbordamiento y QR con logo"
python3 ../scripts/05_limites.py

paso "[resumen] ficheros generados"
ls -1 *.png | sed 's/^/  /' | head -20
echo "  ..."
echo "  total: $(ls -1 *.png | wc -l) PNG"
