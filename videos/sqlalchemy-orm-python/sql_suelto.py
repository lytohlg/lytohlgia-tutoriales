"""Puedes seguir escribiendo SQL: lo que cambia es que los valores van aparte.

text() es SQL escrito a mano, pero con parámetros con nombre: el valor viaja por
otro camino, igual que en el resto de la librería.
"""
from sqlalchemy import text
from sqlalchemy.orm import Session

from modelo import crear_motor

motor = crear_motor()

with Session(motor) as sesion:
    filas = sesion.execute(
        text("SELECT nombre, ciudad FROM clientes WHERE ciudad = :ciudad"),
        {"ciudad": "Sevilla"},
    ).all()
    print("Sevilla:", filas)

    filas = sesion.execute(
        text("SELECT count(*) FROM clientes WHERE nombre = :nombre"),
        {"nombre": "' OR '1'='1"},
    ).all()
    print("inyección:", filas)
