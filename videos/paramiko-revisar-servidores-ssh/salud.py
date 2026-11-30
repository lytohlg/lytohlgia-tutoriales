#!/usr/bin/env python3
"""salud.py -- revisa de una pasada que servidores responden por SSH.

Un comando. Cinco servidores. Te dice cual responde, cual fallo y por que.
Codigo de salida: 0 si todos responden, 1 si alguno tiene problema.
"""
import socket
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import paramiko
from paramiko.ssh_exception import NoValidConnectionsError

identidad = "/opt/demo/claves/id_ed25519"
USUARIO = "ops"
SERVIDORES = [
    ("srv-1", "127.0.0.1", 2221),
    ("srv-2", "127.0.0.1", 2222),
    ("srv-3", "127.0.0.1", 2223),
    ("srv-4", "127.0.0.1", 2224),
    ("srv-5", "127.0.0.1", 2225),
]
ORDEN = "printf 'carga '; uptime | sed 's/.*average: //; s/,.*//'"


def revisa(nombre, host, puerto):
    """Devuelve (nombre, estado, segundos, detalle)."""
    t0 = time.monotonic()
    cliente = paramiko.SSHClient()
    # Solo para la demo: acepta cualquier clave de servidor. En produccion se
    # carga una known_hosts propia (ver escena de limites).
    cliente.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        cliente.connect(
            host, port=puerto, username=USUARIO, key_filename=identidad,
            timeout=3, banner_timeout=3, auth_timeout=3,
        )
        _entrada, salida, _errores = cliente.exec_command(ORDEN)
        texto = salida.read().decode().strip()
        return (nombre, "OK", time.monotonic() - t0, texto)
    except paramiko.AuthenticationException:
        return (nombre, "FALLO", time.monotonic() - t0, "la clave no esta autorizada")
    except (socket.timeout, TimeoutError):
        return (nombre, "FALLO", time.monotonic() - t0, "sin respuesta en 3 s")
    except NoValidConnectionsError:
        return (nombre, "FALLO", time.monotonic() - t0, "nadie escucha en ese puerto")
    except OSError as fallo:
        motivo = {
            ConnectionRefusedError: "nadie escucha en ese puerto",
            ConnectionResetError: "conexion cortada al empezar",
        }.get(type(fallo), type(fallo).__name__)
        return (nombre, "FALLO", time.monotonic() - t0, motivo)
    finally:
        cliente.close()


def main():
    arranque = time.monotonic()
    with ThreadPoolExecutor(max_workers=len(SERVIDORES)) as pool:
        resultados = list(pool.map(lambda s: revisa(*s), SERVIDORES))

    for nombre, estado, segundos, detalle in resultados:
        print(f"{nombre}  {estado:<5}  {segundos:5.2f}s  {detalle}")

    caidos = [r for r in resultados if r[1] != "OK"]
    total = time.monotonic() - arranque
    print()
    print(f"{len(resultados) - len(caidos)}/{len(resultados)} responden"
          f"  -  {len(caidos)} con problema  -  {total:.2f}s en total")
    return 1 if caidos else 0


if __name__ == "__main__":
    sys.exit(main())
