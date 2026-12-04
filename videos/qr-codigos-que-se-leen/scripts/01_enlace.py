#!/usr/bin/env python3
"""Paso 1 — el QR de un enlace, y la prueba de que dentro está el texto.

Genera el PNG y lo imprime en ASCII para revisarlo sin movil; despues lo
decodifica con OpenCV (otra libreria distinta de la que lo creo) y compara.
"""
import qrcode
from qrcode.constants import ERROR_CORRECT_H
import cv2

URL = "https://example.com/carta-del-dia"

qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, box_size=10, border=4)
qr.add_data(URL)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
img.save("url.png")

print("texto de entrada :", URL)
print("version del QR   :", qr.version, "(%d x %d modulos)" % (qr.modules_count, qr.modules_count))
print("correccion       : H (30 %)")
print("PNG              :", img.size, "px")
print()
print("--- el mismo QR en ASCII (para verlo sin movil) ---")
qr.print_ascii(invert=True, out=None)

leido = cv2.QRCodeDetector().detectAndDecode(cv2.imread("url.png", cv2.IMREAD_GRAYSCALE))[0]
print()
print("decodificado     :", repr(leido))
print("coincide         :", "SI" if leido == URL else "NO")
