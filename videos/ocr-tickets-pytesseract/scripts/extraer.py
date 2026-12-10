"""Del texto suelto a tres columnas: comercio, fecha y total.

Las reglas de lectura viven en scripts/lectura.py (se pueden probar por
separado). Aquí solo se recorre la carpeta, se escribe el CSV y se avisa de lo
que no se ha podido leer. Nunca se inventa un dato que la imagen no dice.

Uso: python3 scripts/extraer.py
"""
import csv
from pathlib import Path

from PIL import Image

from lectura import campos

filas = []
for p in sorted(Path("procesadas").glob("*.png")):
    fila = campos(Image.open(p))
    fila["revisar"] = "" if all(fila.values()) else "REVISAR"
    filas.append(fila)

with open("gastos.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["comercio", "fecha", "total", "revisar"])
    w.writeheader()
    w.writerows(filas)

print(f"{'COMERCIO':<24}{'FECHA':<13}{'TOTAL':>8}")
for r in filas:
    print(f"{r['comercio']:<24}{r['fecha']:<13}{r['total']:>8}  {r['revisar']}")
suma = sum(float(r["total"]) for r in filas if r["total"])
print(f"{'':<37}{suma:>8.2f} EUR   ({len(filas)} tickets)")
print("\nescrito: gastos.csv")
