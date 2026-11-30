#!/usr/bin/env python3
"""sube_inventario.py -- mandar un fichero a un servidor por SFTP y comprobarlo.

No basta con "creo que se copio": se compara el hash del fichero en las dos puntas.
"""
import hashlib
import os

import paramiko

LOCAL = "/opt/demo/inventario.csv"
REMOTO = "/home/ops/inventario.csv"


def sha256_local(ruta):
    with open(ruta, "rb") as fichero:
        return hashlib.sha256(fichero.read()).hexdigest()[:16]


cliente = paramiko.SSHClient()
cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cliente.connect("127.0.0.1", port=2222, username="ops",
                key_filename="/opt/demo/claves/id_ed25519", timeout=3)

sftp = cliente.open_sftp()
sftp.put(LOCAL, REMOTO)
datos = sftp.stat(REMOTO)
print(f"subido: {REMOTO}  {datos.st_size} bytes")
print("listado del directorio remoto:", [n for n in sftp.listdir("/home/ops")])

# el hash se calcula en el SERVIDOR, no en nuestra copia
_entrada, salida, _errores = cliente.exec_command(f"sha256sum {REMOTO}")
hash_remoto = salida.read().decode().split()[0][:16]
salida.channel.recv_exit_status()

print("sha256 local :", sha256_local(LOCAL))
print("sha256 servidor:", hash_remoto)
print("coinciden:", sha256_local(LOCAL) == hash_remoto)

sftp.close()
cliente.close()
