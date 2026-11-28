"""Lo que SQLAlchemy NO hace: cambiar una tabla que ya existe.

Añado una columna a la clase y vuelvo a llamar a create_all(). No falla, termina
sin error... y la columna no está, porque create_all solo crea lo que no existe.
Cambiar una tabla ya creada es una migración: eso es otro trabajo (Alembic).
"""
from sqlalchemy import String, select, text
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

from modelo import crear_motor

motor = crear_motor()


class BaseNueva(DeclarativeBase):
    """Una base aparte: es la forma de describir la MISMA tabla con otra forma."""


class ClienteConEmail(BaseNueva):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    ciudad: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(120), default="")


print("== he añadido la columna email a la clase y llamo a create_all ==")
BaseNueva.metadata.create_all(motor)
print("create_all ha terminado sin error")

with Session(motor) as sesion:
    columnas = sesion.execute(text("PRAGMA table_info(clientes)")).all()
    print("columnas REALES en la tabla:", [c[1] for c in columnas])

print()
print("== y al leer la columna nueva ==")
with Session(motor) as sesion:
    try:
        sesion.scalars(select(ClienteConEmail)).all()
        print("ha funcionado")
    except Exception as e:
        print(type(e).__name__ + ":", str(e).splitlines()[0])
