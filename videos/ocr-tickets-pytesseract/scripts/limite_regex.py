"""El límite del regex de importes, medido: hasta tres cifras enteras.

Un ticket de mil doscientos euros NO se lee bien con \\d{1,3}[.,]\\d{2}:
la expresión se queda con los tres últimos dígitos y el número sale mal.
Por eso la columna existe, pero con revisión: más vale un REVISAR que un
importe inventado.

Uso: python3 scripts/limite_regex.py
"""
import re

RE_PRECIO = re.compile(r"\d{1,3}[.,]\d{2}")
CASOS = ["TOTAL 45,55", "TOTAL 6,33", "TOTAL 1.234,56", "TOTAL 12.345,60"]

for caso in CASOS:
    encontrados = RE_PRECIO.findall(caso)
    leido = encontrados[-1] if encontrados else "REVISAR"
    bien = "ok" if leido == caso.split()[-1].replace(".", "") else "MAL si son miles"
    print(f"{caso:<18} → {leido:<9} {bien}")
