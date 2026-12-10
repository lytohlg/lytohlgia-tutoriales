"""Cuánto se fía tesseract de cada palabra: image_to_data y el campo conf.

Para qué sirve de verdad: para saber QUÉ campo hay que mirar a mano antes de
fiarse de la hoja de gastos. Uso: python3 scripts/confianza.py
"""
from pathlib import Path

import pytesseract
from PIL import Image
from pytesseract import Output

PSM = "--psm 6"


def leer(ruta):
    d = pytesseract.image_to_data(Image.open(ruta), lang="spa", config=PSM,
                                  output_type=Output.DICT)
    return [(t.strip(), int(c)) for t, c in zip(d["text"], d["conf"])
            if t.strip() and int(c) >= 0]


for p in sorted(Path("procesadas").glob("*.png")):
    palabras = leer(p)
    dudosas = [t for t, c in palabras if c < 60]
    print(f"{p.stem}  {len(palabras)} palabras, {len(dudosas)} por debajo de 60: "
          f"{dudosas if dudosas else 'ninguna'}")

print("\nt01: las cinco palabras peor leídas")
for t, c in sorted(leer("procesadas/t01.png"), key=lambda x: x[1])[:5]:
    print(f"  conf={c:3d}  {t!r}")
