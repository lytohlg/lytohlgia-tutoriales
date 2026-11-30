#!/usr/bin/env python3
"""reintenta.py -- un servidor puede fallar una vez y estar bien despues.

Reintenta con espera creciente en vez de rendirse al primer error.
"""
import time

import paramiko

identidad = "/opt/demo/claves/id_ed25519"
INTENTOS = 3

for intento in range(1, INTENTOS + 1):
    cliente = paramiko.SSHClient()
    cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        cliente.connect("127.0.0.1", port=2224, username="ops",
                        key_filename=identidad, timeout=2)
        print(f"intento {intento}: conectado")
        break
    except Exception as fallo:
        print(f"intento {intento}: {type(fallo).__name__}")
        if intento < INTENTOS:
            time.sleep(0.5 * intento)
    finally:
        cliente.close()

print()
print(f"{INTENTOS} intentos y sigue sin responder: esto es un fallo de verdad")
