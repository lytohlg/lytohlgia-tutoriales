"""Deja la base en un estado conocido: 3 clientes y 4 pedidos.

Se usa antes de cada prueba para que el resultado no dependa de lo que quedó de la
ejecución anterior. No imprime el SQL (echo apagado): es preparación, no demo.
"""
from sqlalchemy.orm import Session

from modelo import Base, Cliente, Pedido, crear_motor

motor = crear_motor()
Base.metadata.drop_all(motor)
Base.metadata.create_all(motor)

with Session(motor) as sesion:
    sesion.add_all([
        Cliente(nombre="Ana Torres", ciudad="Sevilla",
                pedidos=[Pedido(importe=19.90), Pedido(importe=45.00)]),
        Cliente(nombre="Luis O'Brien", ciudad="Dublín",
                pedidos=[Pedido(importe=120.50)]),
        Cliente(nombre="Marta Ruiz", ciudad="Bilbao",
                pedidos=[Pedido(importe=7.25)]),
    ])
    sesion.commit()

print("base preparada: 3 clientes, 4 pedidos")
