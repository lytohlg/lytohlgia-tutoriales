"""Crear las tablas desde las clases, insertar y consultar sin escribir SQL.

echo=True hace que SQLAlchemy imprima cada consulta que manda a la base: es la
prueba de lo que está pasando por debajo.
"""
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from modelo import Base, Cliente, Pedido, crear_motor

motor = crear_motor()

print("== las tablas que salen de las clases ==")
print(sorted(Base.metadata.tables))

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

    motor.echo = True  # a partir de aquí, se ve el SQL que viaja a la base
    print()
    print("== la consulta de antes, sin escribir el WHERE ==")
    for cliente in sesion.scalars(select(Cliente).where(Cliente.nombre == "Ana Torres")):
        print(cliente.id, cliente.nombre, "-", cliente.ciudad)

    print()
    print("== cuántos pedidos hay ==")
    total = sesion.scalar(select(func.count()).select_from(Pedido))
    print(total, "pedidos")
