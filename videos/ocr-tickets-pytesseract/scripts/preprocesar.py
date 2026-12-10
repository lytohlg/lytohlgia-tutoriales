"""El arreglo que MIDE mejor: aplanar la luz y decirle a tesseract cómo es la página.

Medido sobre las tres fotos (scripts/pasos.py, tabla completa): 12,7% en crudo →
96,8% solo aplanando la luz → 98,4% añadiendo --psm 6. Seguir apilando pasos no
sube (la mediana da 99,2%, ocho décimas; el doble de tamaño y el enfoque, nada), y
binarizar, que es lo que recomienda casi todo el mundo, BAJA a 88,1%: parte las
letras finas. Por eso la receta del vídeo es esta y no la de los tutoriales.

Uso: python3 scripts/preprocesar.py
"""
import sys
from pathlib import Path

import numpy as np
import pytesseract
from PIL import Image, ImageFilter

sys.path.insert(0, "scripts")
from medir import acierto  # noqa: E402

PSM = "--psm 6"  # un bloque de texto uniforme: el ticket, no una página con columnas


def aplanar_luz(ruta, radio=28):
    """Divide la imagen por su propio fondo desenfocado: la sombra desaparece,
    las letras se quedan. Un solo paso, sin binarizar ni inventar umbrales."""
    img = Image.open(ruta).convert("L")
    a = np.asarray(img, dtype=np.float32)
    fondo = np.asarray(img.filter(ImageFilter.GaussianBlur(radio)), dtype=np.float32)
    plano = a / np.maximum(fondo, 1.0) * 200.0
    return Image.fromarray(np.clip(plano, 0, 255).astype(np.uint8))


Path("procesadas").mkdir(exist_ok=True)
notas = []
print("imagen        antes   después")
for p in sorted(Path("fotos").glob("*.jpg")):
    limpia = aplanar_luz(p)
    limpia.save(f"procesadas/{p.stem}.png")
    texto = pytesseract.image_to_string(limpia, lang="spa", config=PSM)
    verdad = Path(f"verdad/{p.stem}.txt").read_text(encoding="utf-8")
    crudo = pytesseract.image_to_string(Image.open(p), lang="spa")
    antes, ahora = acierto(crudo, verdad), acierto(texto, verdad)
    notas.append(ahora)
    print(f"{p.name}      {antes * 100:5.1f}%   {ahora * 100:5.1f}%")

print(f"\nMEDIA: {sum(notas) / len(notas) * 100:.1f}% de palabras correctas")
