#!/usr/bin/env python3
"""Paso 2 — dos QR que no llevan una URL: wifi y tarjeta de contacto.

El contenido es texto con un formato que el movil reconoce:
  WIFI:T:WPA;S:<red>;P:<clave>;;
  BEGIN:VCARD ... END:VCARD
"""
import qrcode
from qrcode.constants import ERROR_CORRECT_M
import cv2

WIFI = "WIFI:T:WPA;S:Casa-Demo;P:clave-de-ejemplo;;"
VCARD = (
    "BEGIN:VCARD\n"
    "VERSION:3.0\n"
    "N:Perez;Ana\n"
    "ORG:Taller de ejemplo\n"
    "EMAIL:ana@example.com\n"
    "END:VCARD"
)


def genera(texto, ruta):
    qr = qrcode.QRCode(error_correction=ERROR_CORRECT_M, box_size=8, border=4)
    qr.add_data(texto)
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save(ruta)
    return qr.version, len(texto)


def lee(ruta):
    return cv2.QRCodeDetector().detectAndDecode(cv2.imread(ruta, cv2.IMREAD_GRAYSCALE))[0]


for nombre, texto, ruta in (("wifi", WIFI, "wifi.png"), ("contacto", VCARD, "vcard.png")):
    ver, n = genera(texto, ruta)
    print("== %s ==" % nombre)
    print("  contenido :", texto.replace("\n", " | "))
    print("  %d caracteres, version %d del QR" % (n, ver))
    leido = lee(ruta)
    print("  decodifica:", "SI" if leido else "NO")
    print("  guardado en:", ruta)
    print()
