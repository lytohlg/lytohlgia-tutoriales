"""Las tablas, descritas una sola vez como clases de Python.

Aquí no hay ni una línea de SQL: el nombre de la tabla, las columnas y la relación
entre clientes y pedidos se declaran como tipos. SQLAlchemy traduce eso a CREATE TABLE
y a consultas cuando se lo pides.
"""
from sqlalchemy import ForeignKey, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

URL = "sqlite:///tienda.db"


class Base(DeclarativeBase):
    pass


class Cliente(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80))
    ciudad: Mapped[str] = mapped_column(String(80))

    # un cliente tiene muchos pedidos; el pedido sabe de quién es
    pedidos: Mapped[list["Pedido"]] = relationship(back_populates="cliente")


class Pedido(Base):
    __tablename__ = "pedidos"

    id: Mapped[int] = mapped_column(primary_key=True)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"))
    importe: Mapped[float]

    cliente: Mapped[Cliente] = relationship(back_populates="pedidos")


def crear_motor(**opciones):
    """El motor habla con la base: aquí, un solo fichero SQLite."""
    return create_engine(URL, **opciones)
