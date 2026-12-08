#!/usr/bin/env python3
"""Genera el CSV sintético que se usa en el vídeo (datos INVENTADOS, semilla fija).

Salida: ventas.csv (12.000 filas) y clientes.csv (400 filas).
Ninguna fila corresponde a una persona o empresa real: nombres y códigos son ficticios.
"""
import csv
import random
from datetime import date, timedelta

random.seed(20261207)

PRODUCTOS = [
    ("Teclado", 24.90),
    ("Ratón", 14.50),
    ("Monitor", 189.00),
    ("Cable HDMI", 8.90),
    ("Webcam", 39.90),
    ("Auriculares", 59.90),
]
CIUDADES = ["Madrid", "Barcelona", "Valencia", "Sevilla", "Bilbao", "Málaga", "Zaragoza"]

inicio = date(2026, 1, 1)
dias = 340

# ── ventas.csv ────────────────────────────────────────────────────────────
filas = []
for i in range(1, 12001):
    f = inicio + timedelta(days=random.randrange(dias))
    prod, precio = random.choice(PRODUCTOS)
    uds = random.choices([1, 2, 3, 4], weights=[70, 20, 7, 3])[0]
    # código de producto con ceros a la izquierda a propósito (el límite del vídeo)
    prod_idx = [p[0] for p in PRODUCTOS].index(prod) + 1
    codigo = f"{prod_idx:03d}"          # 001..006  -> 007 solo si hubiera 7 productos
    filas.append([i, f.isoformat(), prod, uds, f"{precio:.2f}", codigo, random.randint(1, 400)])

# un código que SÍ empieza por ceros y no es un número de producto: el caso límite
filas[10][5] = "007"

filas.sort(key=lambda r: r[1])
with open("ventas.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["id", "fecha", "producto", "unidades", "precio", "codigo", "cliente_id"])
    w.writerows(filas)

# ── clientes.csv ──────────────────────────────────────────────────────────
with open("clientes.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["cliente_id", "nombre", "ciudad"])
    for cid in range(1, 401):
        w.writerow([cid, f"Cliente {cid:03d}", random.choice(CIUDADES)])

print("ventas.csv    :", len(filas), "filas de datos (+1 cabecera)")
print("clientes.csv  : 400 filas de datos (+1 cabecera)")
print("rango de fechas:", filas[0][1], "->", filas[-1][1])
print("aviso: datos sintéticos, generados con semilla fija 20261207")
