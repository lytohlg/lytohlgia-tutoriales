"""Una transacción de verdad: si algo falla a mitad, no queda nada a medias.

Se añade un pedido, se comprueba que está dentro de la transacción y se lanza un
error a propósito, como haría un cobro que no pasa. Después se vuelve a contar.
"""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from modelo import Pedido, crear_motor

motor = crear_motor()

with Session(motor) as sesion:
    print("pedidos antes:", sesion.scalar(select(func.count()).select_from(Pedido)))

try:
    with Session(motor) as sesion:
        sesion.add(Pedido(cliente_id=1, importe=999.00))
        sesion.flush()
        dentro = sesion.scalar(select(func.count()).select_from(Pedido))
        print("dentro de la transacción:", dentro, "pedidos (el 999 ya está puesto)")
        raise RuntimeError("el cobro ha fallado: se cancela el pedido")
except RuntimeError as e:
    print("ERROR:", e)
    print("   -> la sesión se cierra sin confirmar: eso es un rollback")

with Session(motor) as sesion:
    print("pedidos después:", sesion.scalar(select(func.count()).select_from(Pedido)))
