#!/usr/bin/env python3
"""agente.py — el lazo que cierra el circulo: el agente llama a la CLI y lee JSON.

Uso: python3 agente.py urls.txt
Por cada URL imprime: canal elegido, titulo y numero de caracteres de texto util.
"""
import json
import subprocess
import sys

URLS = sys.argv[1] if len(sys.argv) > 1 else "urls.txt"


def leer(url):
    p = subprocess.run(["agent-reach", "read", url],
                       capture_output=True, text=True, timeout=120)
    salida = p.stdout.strip() or p.stderr.strip()
    try:
        return json.loads(salida)
    except json.JSONDecodeError:
        return {"ok": False, "error": {"message": salida[:120]}}


for url in [l.strip() for l in open(URLS) if l.strip() and not l.startswith("#")]:
    d = leer(url)
    if d.get("ok"):
        items = d.get("items") or [{}]
        it = items[0]
        print(f"[{d.get('channel')}] {it.get('title')}")
        print(f"    texto util: {len(it.get('text') or '')} caracteres")
        print(f"    backend   : {d.get('backend')}")
    else:
        err = (d.get("error") or {}).get("message", "sin detalle")
        print(f"[ERROR] {url}\n    {err}")
    print("-" * 60)
