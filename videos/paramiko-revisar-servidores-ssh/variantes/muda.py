"""muda.py -- acepta conexiones en el puerto 2226 y no envía ni un byte.

Es el caso raro del vídeo: el puerto está abierto, pero al otro lado no hay un servidor
SSH que salude. Paramiko se queda esperando y acaba en timeout.
"""
import socket

servidor = socket.socket()
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("127.0.0.1", 2226))
servidor.listen(5)

while True:
    cliente, _ = servidor.accept()
    cliente.settimeout(60)
