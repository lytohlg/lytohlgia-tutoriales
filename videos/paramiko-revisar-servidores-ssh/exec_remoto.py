#!/usr/bin/env python3
"""exec_remoto.py -- ejecutar un comando en un servidor y leer su resultado.

Lo que la CLI de ssh no te da: stdout, stderr y codigo de salida por separado.
"""
import paramiko

cliente = paramiko.SSHClient()
cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
cliente.connect("127.0.0.1", port=2221, username="ops",
                key_filename="/opt/demo/claves/id_ed25519", timeout=3)

_entrada, salida, errores = cliente.exec_command("df -h / | tail -1")
linea = salida.read().decode().strip()
codigo = salida.channel.recv_exit_status()
print("disco:", linea)
print("codigo de salida:", codigo)

_entrada, salida, errores = cliente.exec_command("cat /var/log/no-existe.log")
texto_salida = salida.read().decode().strip()
texto_error = errores.read().decode().strip()
codigo = salida.channel.recv_exit_status()
print("codigo de salida:", codigo)
print("stdout:", repr(texto_salida))
print("stderr:", texto_error)

cliente.close()
