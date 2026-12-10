#!/usr/bin/env bash
# Demo del vídeo «pytesseract: convierte las fotos de tus tickets en una tabla de gastos, sin teclear» — @lytohlgIA
# Los comandos, en el mismo orden que en el vídeo.
set -euo pipefail

echo "== 1. de donde salen las fotos =="
python3 scripts/generar_tickets.py

echo
echo "== 2. OCR tal cual (una linea de pytesseract) =="
python3 scripts/ocr_crudo.py

echo
echo "== 3. cada paso del preprocesado, medido por separado =="
python3 scripts/pasos.py

echo
echo "== 4. el arreglo: aplanar la luz y decirle el tipo de pagina =="
python3 scripts/preprocesar.py

echo
echo "== 5. cuanto se fia tesseract de cada palabra =="
python3 scripts/confianza.py

echo
echo "== 6. del texto a las tres columnas =="
python3 scripts/extraer.py

echo
echo "== 7. el limite del patron de importes (con cifras de miles) =="
python3 scripts/limite_regex.py
