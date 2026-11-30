#!/usr/bin/env python3
"""disco.py -- una regla de negocio: avisa si el disco pasa del umbral.

Uso: python3 disco.py <porcentaje>
Devuelve 0 si esta por debajo, 1 si lo pasa.
"""
import sys

import paramiko

identidad = "/opt/demo/claves/id_ed25519"
UMBRAL = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0

cliente = paramiko.SSHClient()
cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cliente.connect("127.0.0.1", port=2222, username="ops", key_filename=identidad)

_entrada, salida, _errores = cliente.exec_command("df -P / | tail -1")
linea = salida.read().decode().split()
cliente.close()

uso = float(linea[4].rstrip("%"))
print(f"montaje {linea[5]}  uso {uso}%  umbral {UMBRAL}%")
if uso > UMBRAL:
    print("ALERTA: el disco ha pasado el umbral")
    sys.exit(1)
print("dentro del umbral")
