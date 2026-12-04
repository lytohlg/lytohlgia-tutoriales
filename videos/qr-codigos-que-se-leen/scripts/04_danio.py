#!/usr/bin/env python3
"""Paso 4 — por que un QR rayado sigue leyendose: el nivel de correccion.

Mismo texto, mismo tamano, dos niveles: H (30 %) y L (7 %). Se tapa EXACTAMENTE
la misma zona de los dos y se mide cual sigue devolviendo el texto.
"""
import qrcode
from qrcode.constants import ERROR_CORRECT_H, ERROR_CORRECT_L
import cv2

TEXTO = "https://example.com/entrada/0007"


def genera(nivel, ruta):
    qr = qrcode.QRCode(error_correction=nivel, box_size=10, border=4)
    qr.add_data(TEXTO)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")
    img.save(ruta)
    return qr.version


def tapar(ruta, fraccion):
    """Pinta de blanco un rectangulo: simula una pegatina o un golpe."""
    a = cv2.imread(ruta)
    alto, ancho = a.shape[:2]
    x1, x2 = int(ancho * 0.30), int(ancho * 0.30 + ancho * fraccion)
    y1, y2 = int(alto * 0.30), int(alto * 0.30 + alto * fraccion)
    a[y1:y2, x1:x2] = 255
    cv2.imwrite(ruta, a)
    return (x2 - x1) * (y2 - y1) / float(ancho * alto)


for nombre, nivel in (("H (30 %)", ERROR_CORRECT_H),
                      ("L ( 7 %)", ERROR_CORRECT_L)):
    ruta = "danio-%s.png" % nombre.split()[0]
    ver = genera(nivel, ruta)
    area = tapar(ruta, 0.22)
    leido = cv2.QRCodeDetector().detectAndDecode(cv2.imread(ruta, cv2.IMREAD_GRAYSCALE))[0]
    print("nivel %s  version %d  zona tapada %.0f %%  ->  %s" % (
        nombre, ver, area * 100,
        ("LEE: " + leido) if leido else "NO LEE"))
