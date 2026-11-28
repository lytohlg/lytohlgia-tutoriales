"""Los dos casos que rompían el SQL a mano, ahora con el ORM.

El valor no se pega dentro de la consulta: viaja aparte. Eso es lo que cambia todo.
"""
from sqlalchemy import select
from sqlalchemy.orm import Session

from modelo import Cliente, crear_motor

motor = crear_motor(echo=True)

with Session(motor) as sesion:
    for nombre in ["Luis O'Brien", "' OR '1'='1"]:
        print(f"\n== buscando: {nombre!r} ==")
        filas = sesion.scalars(select(Cliente).where(Cliente.nombre == nombre)).all()
        print("filas:", [(c.id, c.nombre) for c in filas])
