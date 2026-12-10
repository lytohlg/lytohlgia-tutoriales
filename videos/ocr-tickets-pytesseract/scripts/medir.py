"""Medir el acierto del OCR: cuántas palabras de la verdad de referencia salen.

No mide 'parecido': cuenta palabras exactas. Una palabra mal escrita (TALADR0)
no cuenta como acertada, que es lo justo cuando el dato va a acabar en una hoja
de gastos.
"""
import difflib
import re


def palabras(texto):
    return re.findall(r"[a-z0-9]+", texto.lower())


def acierto(ocr, verdad):
    ref, leido = palabras(verdad), palabras(ocr)
    if not ref:
        return 0.0
    m = difflib.SequenceMatcher(None, ref, leido)
    iguales = sum(b.size for b in m.get_matching_blocks())
    return iguales / len(ref)
