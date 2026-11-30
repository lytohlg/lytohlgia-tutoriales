#!/usr/bin/env python3
"""lista_remota.py -- bajar lo que hay en el servidor sin abrir una sesion.

Uso: python3 lista_remota.py
"""
import hashlib

import paramiko

identidad = "/opt/demo/claves/id_ed25519"
DESTINO = "/tmp/inventario_bajado.csv"


def sha256_local(ruta):
    with open(ruta, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


cliente = paramiko.SSHClient()
cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cliente.connect("127.0.0.1", port=2222, username="ops", key_filename=identidad)

sftp = cliente.open_sftp()
print("lo que hay en el home del servidor:")
for ficha in sftp.listdir_attr("."):
    print(f"  {ficha.filename:<20} {ficha.st_size} bytes")

sftp.get("inventario.csv", DESTINO)
sftp.close()
cliente.close()

print()
print(f"bajado a {DESTINO}")
print("sha256 bajado:", sha256_local(DESTINO)[:16])
print("sha256 local :", sha256_local("/opt/demo/inventario.csv")[:16])
