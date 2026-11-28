"""El problema que aparece cuando ya lo estás usando: una consulta por cliente.

Se cuentan las consultas SELECT que llegan a la base. Primero con carga perezosa
(la de por defecto) y después pidiendo los pedidos de golpe con selectinload.
"""
from sqlalchemy import event, select
from sqlalchemy.orm import Session, selectinload

from modelo import Cliente, crear_motor

motor = crear_motor()
contador = {"n": 0}


@event.listens_for(motor, "before_cursor_execute")
def _cuenta(conn, cursor, statement, parameters, context, executemany):
    if statement.lstrip().upper().startswith("SELECT"):
        contador["n"] += 1


with Session(motor) as sesion:
    clientes = sesion.scalars(select(Cliente)).all()
    for cliente in clientes:
        sum(p.importe for p in cliente.pedidos)
    print(f"{len(clientes)} clientes, carga perezosa: {contador['n']} consultas")

contador["n"] = 0
with Session(motor) as sesion:
    clientes = sesion.scalars(
        select(Cliente).options(selectinload(Cliente.pedidos))
    ).all()
    for cliente in clientes:
        sum(p.importe for p in cliente.pedidos)
    print(f"{len(clientes)} clientes, con selectinload:  {contador['n']} consultas")
