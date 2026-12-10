"""Dónde está cada campo en el texto de un ticket. Sin efectos: solo funciones.

El importe se lee en dos pasos, y el orden importa:

1. se localiza la línea del TOTAL con image_to_data (tesseract devuelve cajas,
   no solo texto);
2. se recorta SOLO la zona del número y se lee aparte con --psm 7 (una sola
   línea de números). Metiendo la palabra TOTAL y el hueco de en medio, el motor
   devuelve 45,59; recortando el número, devuelve 45,55 con confianza 96.
"""
import csv
import re

import pytesseract
from PIL import Image
from pytesseract import Output

RE_FECHA = re.compile(r"\b\d{2}/\d{2}/\d{4}\b")
RE_PRECIO = re.compile(r"\d{1,3}[.,]\d{2}")
CFG_NUMEROS = "--psm 7 -c tessedit_char_whitelist=0123456789,."


def caja_total(img):
    """Caja de la línea del TOTAL: (x0, y0, x1, y1), empezando en el primer dígito."""
    d = pytesseract.image_to_data(img, lang="spa", config="--psm 6",
                                  output_type=Output.DICT)
    lineas = {}
    for i, t in enumerate(d["text"]):
        if t.strip():
            lineas.setdefault((d["block_num"][i], d["par_num"][i], d["line_num"][i]),
                              []).append(i)
    for idxs in lineas.values():
        texto = " ".join(d["text"][i] for i in idxs).upper()
        if "TOTAL" in texto.replace("0", "O"):
            nums = [i for i in idxs if re.search(r"\d", d["text"][i])]
            if not nums:
                return None
            return (min(d["left"][i] for i in nums) - 6,
                    min(d["top"][i] for i in idxs) - 6,
                    max(d["left"][i] + d["width"][i] for i in idxs) + 6,
                    max(d["top"][i] + d["height"][i] for i in idxs) + 6)
    return None


def leer_total(img):
    """El importe del TOTAL, o cadena vacía si la imagen no lo dice."""
    caja = caja_total(img)
    if caja is None:
        return ""
    fr = img.crop((max(caja[0], 0), max(caja[1], 0),
                   min(caja[2], img.width), min(caja[3], img.height)))
    grande = fr.resize((fr.width * 2, fr.height * 2), Image.Resampling.LANCZOS)
    texto = pytesseract.image_to_string(grande, config=CFG_NUMEROS)
    precio = RE_PRECIO.search(texto)
    if precio:
        return precio.group(0).replace(",", ".")
    libre = pytesseract.image_to_string(grande, lang="spa", config="--psm 7")
    precios = RE_PRECIO.findall(libre)
    return precios[-1].replace(",", ".") if precios else ""


def campos(img):
    """Comercio, fecha y total. Lo que no está en la imagen queda vacío."""
    texto = pytesseract.image_to_string(img, lang="spa", config="--psm 6")
    lineas = [l.strip() for l in texto.splitlines() if l.strip()]
    comercio = next((l for l in lineas if len(re.findall(r"[A-Za-zÁÉÍÓÚÑ]", l)) >= 4), "")
    fecha = RE_FECHA.search(texto)
    return {"comercio": comercio, "fecha": fecha.group(0) if fecha else "",
            "total": leer_total(img)}
