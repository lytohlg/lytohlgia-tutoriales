"""¿Cuánto aporta cada paso del preprocesado? Se mide, no se opina.

Cada variante se aplica a las tres fotos y se compara con la verdad de
referencia. La receta final del vídeo es la que MIDE mejor, no la que suena
mejor. Uso: python3 scripts/pasos.py
"""
import sys
from pathlib import Path

import numpy as np
import pytesseract
from PIL import Image, ImageFilter

sys.path.insert(0, "scripts")
from medir import acierto  # noqa: E402


def luz_plana(img, radio=28):
    a = np.asarray(img, dtype=np.float32)
    fondo = np.asarray(img.filter(ImageFilter.GaussianBlur(radio)), dtype=np.float32)
    return Image.fromarray(np.clip(a / np.maximum(fondo, 1.0) * 200.0, 0, 255)
                           .astype(np.uint8))


def binarizar(img, factor=0.92):
    a = np.asarray(img, dtype=np.float32)
    return Image.fromarray(np.where(a < a.mean() * factor, 0, 255).astype(np.uint8))


def variantes(img, ruta=None):
    """Devuelve [(nombre, fuente)] acumulando los pasos en orden.

    "crudo" se mide con el FICHERO, no con una copia en memoria: así el número
    coincide con scripts/ocr_crudo.py (tesseract decodifica el JPEG a su manera,
    y medir de otra forma daba 25% donde el crudo real da 12%).
    """
    salida = [("crudo", Image.open(ruta) if ruta else img)]
    img = luz_plana(img)
    salida.append(("+ luz plana", img))
    img = img.filter(ImageFilter.MedianFilter(3))
    salida.append(("+ mediana", img))
    img = img.resize((img.width * 2, img.height * 2), Image.Resampling.LANCZOS)
    salida.append(("+ x2", img))
    img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=140, threshold=3))
    salida.append(("+ enfoque", img))
    img = binarizar(img)
    salida.append(("+ binarizado", img))
    return salida


fotos = sorted(Path("fotos").glob("*.jpg"))
acum = {}
for p in fotos:
    base = Image.open(p).convert("L")
    verdad = Path(f"verdad/{p.stem}.txt").read_text(encoding="utf-8")
    for nombre, fuente in variantes(base, str(p)):
        for psm in ("3", "6"):
            clave = f"{nombre}  psm {psm}"
            texto = pytesseract.image_to_string(fuente, lang="spa", config=f"--psm {psm}")
            acum.setdefault(clave, []).append(acierto(texto, verdad))

print(f"{'variante':<26}{'media 3 fotos':>14}")
for clave, notas in acum.items():
    print(f"{clave:<26}{sum(notas) / len(notas) * 100:13.1f}%")

mejor = max(acum.items(), key=lambda kv: sum(kv[1]) / len(kv[1]))
print(f"\nMEJOR: {mejor[0]}  →  {sum(mejor[1]) / len(mejor[1]) * 100:.1f}%")
