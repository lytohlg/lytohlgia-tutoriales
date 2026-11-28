"""La relación entre las dos tablas: los pedidos de cada cliente y el total por cliente.

En la primera parte recorro los pedidos de cada cliente sin escribir el JOIN: lo
resuelve relationship(). En la segunda lo escribo yo con select().join(), y el
echo de la segunda sesión nos enseña el SQL que genera.
"""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from modelo import Cliente, Pedido, crear_motor

motor = crear_motor()

print("== los pedidos de cada cliente, sin escribir el JOIN ==")
with Session(motor) as sesion:
    for cliente in sesion.scalars(select(Cliente).order_by(Cliente.nombre)):
        total = sum(p.importe for p in cliente.pedidos)
        print(f"{cliente.nombre:14s} {len(cliente.pedidos)} pedidos {total:8.2f} EUR")

print()
print("== el total por cliente, sumado por la base de datos ==")
motor.echo = True  # a partir de aquí, el SQL del JOIN a la vista
with Session(motor) as sesion:
    filas = sesion.execute(
        select(Cliente.nombre, func.count(Pedido.id), func.sum(Pedido.importe))
        .join(Pedido)
        .group_by(Cliente.id)
        .order_by(Cliente.nombre)
    ).all()
    for nombre, cuantos, total in filas:
        print(f"{nombre:14s} {cuantos} pedidos {total:8.2f} EUR")
