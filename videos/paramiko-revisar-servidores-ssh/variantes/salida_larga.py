#!/usr/bin/env python3
"""salida_larga.py -- ejecutar un comando y ver la salida mientras llega.

En vez de esperar a que termine: se lee el canal y se imprime linea a linea.
"""
import time

import paramiko

identidad = "/opt/demo/claves/id_ed25519"

cliente = paramiko.SSHClient()
cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cliente.connect("127.0.0.1", port=2223, username="ops", key_filename=identidad)

_entrada, salida, _errores = cliente.exec_command(
    'for i in 1 2 3 4 5; do echo "paso $i hecho"; sleep 1; done')

arranque = time.monotonic()
for linea in salida:
    print(f"{time.monotonic() - arranque:4.1f}s  {linea.rstrip()}")

print("codigo de salida:", salida.channel.recv_exit_status())
cliente.close()
