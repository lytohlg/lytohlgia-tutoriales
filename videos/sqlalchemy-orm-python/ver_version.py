"""La versión instalada y una consulta a la base que ya existe."""
import sqlalchemy
from sqlalchemy import select
from sqlalchemy.orm import Session

from modelo import Cliente, crear_motor

print("SQLAlchemy", sqlalchemy.__version__)

with Session(crear_motor()) as sesion:
    nombres = sesion.scalars(select(Cliente.nombre)).all()

print("clientes en la base:", nombres)
