"""El SQL exacto que ha escrito la librería para crear estas dos tablas.

No es una ilustración: es el DDL que se compila desde las clases del modelo.
Se parte en líneas cortas para que se lea entero en una pantalla estrecha:
el texto es el mismo, solo cambia dónde se corta la línea.
"""
import textwrap

from sqlalchemy.schema import CreateTable

from modelo import Cliente, Pedido, crear_motor

motor = crear_motor()

for tabla in (Cliente.__table__, Pedido.__table__):
    print(f"-- {tabla.name} --")
    ddl = str(CreateTable(tabla).compile(motor))
    for linea in ddl.splitlines():
        linea = linea.strip()
        if not linea:
            continue
        for trozo in textwrap.wrap(linea, width=42):
            print("  " + trozo)
    print()
