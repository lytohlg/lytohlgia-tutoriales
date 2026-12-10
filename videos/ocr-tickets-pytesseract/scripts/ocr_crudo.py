"""Lee las fotos tal cual llegan del móvil: una línea de pytesseract y nada más.

Uso: python3 scripts/ocr_crudo.py
"""
import sys
from pathlib import Path

import pytesseract
from PIL import Image

sys.path.insert(0, "scripts")
from medir import acierto  # noqa: E402

fotos = sorted(Path("fotos").glob("*.jpg"))
print(f"fotos: {len(fotos)}  ·  idioma: spa  ·  sin tocar la imagen\n")

notas = []
for p in fotos:
    texto = pytesseract.image_to_string(Image.open(p), lang="spa")
    verdad = Path(f"verdad/{p.stem}.txt").read_text(encoding="utf-8")
    nota = acierto(texto, verdad)
    notas.append(nota)
    if p.name == "t01.jpg":
        print(f"--- lo que devuelve tesseract en {p.name} ---")
        print(texto.strip()[:520])
        print("--- fin ---\n")
    print(f"{p.name}: {nota * 100:5.1f}% de palabras correctas")

print(f"\nMEDIA SIN PREPROCESAR: {sum(notas) / len(notas) * 100:.1f}%")
