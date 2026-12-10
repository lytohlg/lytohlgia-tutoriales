"""Genera tres tickets de compra y los convierte en 'fotos' difíciles.

Nada aquí es una foto real: son imágenes que se generan en el contenedor y se
estropean a propósito (giro, sombra, desenfoque, ruido, JPEG). Se hace así porque
así SÍ tenemos la verdad de referencia (verdad/t01.txt) y podemos medir cuántas
palabras acierta el OCR, en vez de opinar sobre una foto de verdad.

Uso: python3 scripts/generar_tickets.py
"""
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FUENTE = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

TICKETS = {
    "t01": dict(
        comercio="FERRETERIA LOPEZ", cif="CIF B87654321",
        direccion="Calle Mayor 14 - 28013 Madrid",
        fecha="04/03/2026", hora="17:42",
        lineas=[("TORNILLOS 4X40", "3,20"), ("CINTA AISLANTE", "2,45"),
                ("TALADRO 500W", "39,90")],
        total="45,55", pago="EFECTIVO",
    ),
    "t02": dict(
        comercio="SUPERMERCADO ALBA", cif="CIF A28112233",
        direccion="Av. de la Paz 8 - 28004 Madrid",
        fecha="11/03/2026", hora="09:15",
        lineas=[("LECHE ENTERA 1L", "1,09"), ("PAN DE MOLDE", "1,45"),
                ("CAFE MOLIDO 250G", "3,79")],
        total="6,33", pago="TARJETA",
    ),
    "t03": dict(
        comercio="TALLER RUIZ", cif="CIF B45998877",
        direccion="Calle Industria 22 - 28021 Madrid",
        fecha="19/03/2026", hora="12:05",
        lineas=[("CAMBIO ACEITE", "45,00"), ("FILTRO AIRE", "18,50"),
                ("MANO DE OBRA", "20,00")],
        total="83,50", pago="TARJETA",
    ),
}


def texto_verdad(t):
    """El texto exacto que hay impreso en el ticket (la verdad de referencia)."""
    filas = [t["comercio"], t["cif"], t["direccion"], "",
             f"FECHA {t['fecha']}  HORA {t['hora']}", "-" * 32]
    for nombre, precio in t["lineas"]:
        filas.append(f"{nombre:<22}{precio:>8}")
    filas += ["-" * 32, f"{'TOTAL':<22}{t['total']:>8}",
              f"PAGO {t['pago']}", "", "GRACIAS POR SU COMPRA"]
    return "\n".join(filas)


def dibujar(t):
    # 760 de ancho: la linea del TOTAL (30 caracteres a 34 px) mide 612 y con
    # margen no cabe en 620 -- con 620 se recortaban los dos ultimos digitos.
    img = Image.new("L", (760, 900), 250)
    d = ImageDraw.Draw(img)
    f_tit = ImageFont.truetype(FUENTE, 34)
    f = ImageFont.truetype(FUENTE, 26)
    d.text((40, 40), t["comercio"], font=f_tit, fill=15)
    y = 95
    for linea in (t["cif"], t["direccion"]):
        d.text((40, y), linea, font=f, fill=35)
        y += 38
    y += 18
    d.text((40, y), f"FECHA {t['fecha']}  HORA {t['hora']}", font=f, fill=35)
    y += 48
    d.text((40, y), "-" * 32, font=f, fill=60)
    y += 42
    for nombre, precio in t["lineas"]:
        d.text((40, y), f"{nombre:<22}{precio:>8}", font=f, fill=20)
        y += 38
    d.text((40, y), "-" * 32, font=f, fill=60)
    y += 42
    d.text((40, y), f"{'TOTAL':<22}{t['total']:>8}", font=f_tit, fill=10)
    y += 52
    d.text((40, y), f"PAGO {t['pago']}", font=f, fill=35)
    d.text((40, y + 60), "GRACIAS POR SU COMPRA", font=f, fill=45)
    return img


def estropear(img, angulo, sombra, desenfoque, ruido, semilla):
    """Convierte el ticket limpio en algo parecido a la foto que hace el móvil."""
    rng = np.random.default_rng(semilla)
    img = img.convert("L").rotate(angulo, resample=Image.Resampling.BICUBIC,
                                  expand=True, fillcolor=250)
    a = np.asarray(img, dtype=np.float32)
    # sombra: una luz que cae de un lado (multiplica el brillo por una rampa)
    h, w = a.shape
    if sombra == "izquierda":
        rampa = np.linspace(0.45, 1.0, w)[None, :]
    elif sombra == "derecha":
        rampa = np.linspace(1.0, 0.50, w)[None, :]
    else:  # "arriba"
        rampa = np.linspace(0.50, 1.0, h)[:, None]
    a = a * rampa + rng.normal(0, ruido, a.shape)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    img = img.filter(ImageFilter.GaussianBlur(desenfoque))
    return img


CONFIG = {
    "t01": dict(angulo=2.5, sombra="izquierda", desenfoque=1.1, ruido=14, semilla=1),
    "t02": dict(angulo=-2.0, sombra="derecha", desenfoque=1.3, ruido=16, semilla=2),
    "t03": dict(angulo=3.2, sombra="arriba", desenfoque=1.0, ruido=12, semilla=3),
}

if __name__ == "__main__":
    Path("fotos").mkdir(exist_ok=True)
    Path("verdad").mkdir(exist_ok=True)
    for nombre, t in TICKETS.items():
        limpio = dibujar(t)
        foto = estropear(limpio, **CONFIG[nombre])
        foto.save(f"fotos/{nombre}.jpg", quality=45)
        Path(f"verdad/{nombre}.txt").write_text(texto_verdad(t), encoding="utf-8")
        print(f"fotos/{nombre}.jpg  {foto.size[0]}x{foto.size[1]}  "
              f"{Path(f'fotos/{nombre}.jpg').stat().st_size // 1024} KB")
    print(f"{len(TICKETS)} fotos + verdad de referencia en verdad/")
