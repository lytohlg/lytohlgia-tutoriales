"""El ORM sabe qué ha cambiado: no hay que escribir el UPDATE a mano.

Se cambia el importe de un pedido, se confirma, y se comprueba leyendo la base.
"""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from modelo import Pedido, crear_motor

motor = crear_motor(echo=True)

with Session(motor) as sesion:
    pedido = sesion.scalars(select(Pedido).where(Pedido.importe == 7.25)).one()
    print("antes:", pedido.id, pedido.importe)
    pedido.importe = 9.99
    sesion.commit()  # aquí se genera el UPDATE

with Session(motor) as sesion:
    filas = sesion.execute(select(Pedido.id, Pedido.importe).order_by(Pedido.id)).all()
    print("después:", filas)
    print("total de pedidos:", sesion.scalar(select(func.count()).select_from(Pedido)))
