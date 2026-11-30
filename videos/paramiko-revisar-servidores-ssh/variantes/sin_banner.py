#!/usr/bin/env python3
"""sin_banner.py -- un puerto abierto no es un servidor.

El puerto 2226 acepta la conexion y no dice nada. Paramiko espera el
saludo del protocolo y se rinde pasado el tiempo limite.
"""
import logging

import paramiko

# paramiko escribe el traceback completo por su logger: aqui sobra
logging.getLogger("paramiko").setLevel(logging.CRITICAL)

identidad = "/opt/demo/claves/id_ed25519"

cliente = paramiko.SSHClient()
cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
try:
    cliente.connect("127.0.0.1", port=2226, username="ops",
                    key_filename=identidad, timeout=3, banner_timeout=2)
    print("conectado (no esperado)")
except paramiko.SSHException as fallo:
    print("SSHException:", fallo)
    print("el puerto estaba abierto, pero no habia un servidor al otro lado")
finally:
    cliente.close()
