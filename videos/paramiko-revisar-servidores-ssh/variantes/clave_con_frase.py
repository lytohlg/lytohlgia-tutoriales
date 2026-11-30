#!/usr/bin/env python3
"""clave_con_frase.py -- una clave privada puede llevar frase de paso.

Dos intentos: sin la frase (no se puede ni abrir la clave) y con la frase.
"""
import paramiko

identidad = "/opt/demo/claves/id_con_frase"
DESTINO = ("127.0.0.1", 2222)

print("intento 1: sin la frase de paso")
cliente = paramiko.SSHClient()
cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
try:
    cliente.connect(*DESTINO, username="ops", key_filename=identidad, timeout=3)
    print("  dentro (esto no deberia pasar)")
except paramiko.PasswordRequiredException:
    print("  PasswordRequiredException: la clave esta cifrada, no se puede leer")
finally:
    cliente.close()

print()
print("intento 2: con la frase de paso")
cliente = paramiko.SSHClient()
cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cliente.connect(*DESTINO, username="ops", key_filename=identidad, timeout=3,
                passphrase="lab-demo")
_entrada, salida, _errores = cliente.exec_command("whoami && hostname")
print("  dentro como:", salida.read().decode().split("\n")[0])
cliente.close()
