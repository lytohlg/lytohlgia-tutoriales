#!/usr/bin/env python3
"""Paso 3 — 100 entradas de un evento, cada una con su QR, comprobadas antes de imprimir.

Cada QR lleva el numero de entrada dentro. Al final se decodifica una muestra fija
y se compara con lo que se escribio: si uno no coincide, el script lo dice.
"""
import qrcode
from qrcode.constants import ERROR_CORRECT_M
import cv2

TOTAL = 100
MUESTRA = [1, 7, 23, 42, 58, 74, 89, 100]
texto = "EVENTO-DEMO|ENTRADA:{:03d}"

qr = qrcode.QRCode(error_correction=ERROR_CORRECT_M, box_size=6, border=4)
for i in range(1, TOTAL + 1):
    qr.clear()
    qr.add_data(texto.format(i))
    qr.make(fit=True)
    qr.make_image(fill_color="black", back_color="white").save("entrada-%03d.png" % i)

print("generadas:", TOTAL, "entradas (entrada-001.png ... entrada-%03d.png)" % TOTAL)
print()
print("comprobando una muestra de %d:" % len(MUESTRA))
ok = fallos = 0
for i in MUESTRA:
    esperado = texto.format(i)
    leido = cv2.QRCodeDetector().detectAndDecode(
        cv2.imread("entrada-%03d.png" % i, cv2.IMREAD_GRAYSCALE))[0]
    bien = leido == esperado
    ok += bien
    fallos += not bien
    print("  entrada-%03d  %-28s  %s" % (i, leido or "(no lee)", "OK" if bien else "FALLA"))
print()
print("resultado: %d correctas, %d fallos" % (ok, fallos))
