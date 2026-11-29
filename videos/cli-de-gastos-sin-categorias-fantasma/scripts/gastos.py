"""Gastos del mes sin hoja de calculo."""
import json
from enum import Enum
from pathlib import Path

import typer

FICHERO = Path("gastos.json")
app = typer.Typer(help="Apunta gastos y mira el total por categoria.")


class Categoria(str, Enum):
    comida = "comida"
    transporte = "transporte"
    ocio = "ocio"


def guarda(importe: float, categoria: Categoria) -> None:
    datos = json.loads(FICHERO.read_text()) if FICHERO.exists() else []
    datos.append({"importe": importe, "categoria": categoria.value})
    FICHERO.write_text(json.dumps(datos, indent=1))


@app.command()
def add(importe: float, categoria: Categoria):
    """Apunta un gasto."""
    if importe <= 0:
        raise typer.BadParameter("el importe tiene que ser mayor que cero")
    guarda(importe, categoria)
    typer.echo(f"apuntado {importe:.2f} en {categoria.value}")


@app.command()
def resumen():
    """Total por categoria."""
    datos = json.loads(FICHERO.read_text()) if FICHERO.exists() else []
    totales = {}
    for g in datos:
        totales[g["categoria"]] = totales.get(g["categoria"], 0) + g["importe"]
    for cat, total in sorted(totales.items()):
        typer.echo(f"{cat:<12} {total:8.2f}")
    typer.echo(f"{'TOTAL':<12} {sum(totales.values()):8.2f}")


if __name__ == "__main__":
    app()
