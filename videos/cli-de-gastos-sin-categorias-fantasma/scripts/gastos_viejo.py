"""La version de antes: argparse a mano, sin validar la categoria."""
import argparse
import json
from pathlib import Path

FICHERO = Path("gastos.json")


def guarda(importe, categoria):
    datos = json.loads(FICHERO.read_text()) if FICHERO.exists() else []
    datos.append({"importe": importe, "categoria": categoria})
    FICHERO.write_text(json.dumps(datos, indent=1))


def resumen():
    datos = json.loads(FICHERO.read_text()) if FICHERO.exists() else []
    totales = {}
    for g in datos:
        totales[g["categoria"]] = totales.get(g["categoria"], 0) + g["importe"]
    for cat, total in sorted(totales.items()):
        print(f"{cat:<12} {total:8.2f}")
    print(f"{'TOTAL':<12} {sum(totales.values()):8.2f}")


p = argparse.ArgumentParser(description="Gastos del mes")
sub = p.add_subparsers(dest="cmd", required=True)

a = sub.add_parser("add", help="Apunta un gasto")
a.add_argument("importe", type=float)
a.add_argument("categoria", help="comida, transporte u ocio")

sub.add_parser("resumen", help="Total por categoria")

args = p.parse_args()
if args.cmd == "add":
    guarda(args.importe, args.categoria)
    print(f"apuntado {args.importe:.2f} en {args.categoria}")
elif args.cmd == "resumen":
    resumen()
