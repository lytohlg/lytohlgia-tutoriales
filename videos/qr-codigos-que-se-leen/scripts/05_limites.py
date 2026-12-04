#!/usr/bin/env python3
"""Paso 5 — los limites, medidos: cuanto cabe, que pasa al pasarse y el QR con logo.

(1) Capacidad maxima por version con correccion M, medida probando longitudes.
(2) Que hace la libreria cuando el texto no cabe.
(3) Un QR con logo incrustado: se genera y se intenta leer.
"""
import qrcode
from qrcode.constants import ERROR_CORRECT_M, ERROR_CORRECT_H
from qrcode.exceptions import DataOverflowError
from qrcode.image.styledpil import StyledPilImage
from PIL import Image, ImageDraw
import cv2


def cabe(version, texto):
    qr = qrcode.QRCode(version=version, error_correction=ERROR_CORRECT_M, box_size=4, border=4)
    qr.add_data(texto)
    try:
        qr.make(fit=False)
        return True
    except DataOverflowError:
        return False


def capacidad(version):
    bajo, alto = 0, 4000
    while bajo < alto:
        medio = (bajo + alto + 1) // 2
        if cabe(version, "A" * medio):
            bajo = medio
        else:
            alto = medio - 1
    return bajo


print("capacidad maxima con correccion M (caracteres 'A'):")
for v in (1, 10, 25, 40):
    print("  version %2d -> %4d caracteres" % (v, capacidad(v)))

print()
print("intento meter 4000 caracteres en una version 1:")
try:
    qr = qrcode.QRCode(version=1, error_correction=ERROR_CORRECT_M)
    qr.add_data("A" * 4000)
    qr.make(fit=False)
    print("  (no deberia llegar aqui)")
except DataOverflowError as e:
    print("  DataOverflowError:", e)

print()
print("QR con logo incrustado (nivel H, el que deja sitio para tapar):")
logo = Image.new("RGBA", (120, 120), (255, 255, 255, 255))
d = ImageDraw.Draw(logo)
d.ellipse((10, 10, 110, 110), fill=(200, 30, 30, 255))
logo.save("logo.png")

qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, box_size=12, border=4)
qr.add_data("https://example.com/con-logo")
qr.make(fit=True)
img = qr.make_image(image_factory=StyledPilImage, embeded_image_path="logo.png")
img.save("con-logo.png")
leido = cv2.QRCodeDetector().detectAndDecode(cv2.imread("con-logo.png", cv2.IMREAD_GRAYSCALE))[0]
print("  con logo, nivel H ->", ("LEE: " + leido) if leido else "NO LEE")
