# Tu script no avisa cuando escribes mal una opción: Typer lo rechaza por ti

> Material del vídeo **Tu script no avisa cuando escribes mal una opción: Typer lo rechaza por ti** del canal [@lytohlgIA](https://www.youtube.com/@lytohlgIA).
> Aquí está exactamente lo que se ejecuta en el vídeo, listo para que lo reproduzcas tú.

## El problema
Un script de gastos apunta lo que le pasas y te da el total por categoría. Escribes `comdia` en vez de
`comida` y el script **no dice nada**: guarda la categoría tal cual. Una semana después el resumen tiene
una categoría que nadie creó, y el total no cuadra.

No es un fallo del programa: es que nadie comprobó el valor. Y comprobarlo a mano, opción por opción,
es justo la parte que da pereza — leer la opción, convertirla al tipo, validar el rango y escribir su
texto de ayuda. Media hora por opción, y el fallo lo descubre quien usa el script.

## Qué vas a conseguir
El mismo comando de gastos, en la mitad de líneas, con la categoría mal escrita **rechazada en el
momento**: mensaje claro, código de salida 2 y nada escrito en disco. Además, sin escribir una línea de
ayuda:

- ayuda generada del docstring y de los tipos,
- errores de tipo con código de salida 2,
- subcomandos a partir de funciones,
- autocompletado de shell,
- y pruebas del CLI sin teclear, con el invocador que trae el propio paquete.

Lo que **no** consigue (y el vídeo lo dice): no es una interfaz gráfica ni un menú interactivo; un tipo
raro pide su función de conversión; el autocompletado hay que activarlo por shell; y no arregla la
lógica — si el total está mal calculado, seguirá mal.

## Requisitos
**Software**
- Sistema: Linux, macOS o Windows con WSL2 (los comandos son de shell).
- Docker instalado (`docker --version`, versión 20.10 o superior) — si no lo tienes:
  https://docs.docker.com/get-docker/
- Python 3.12 o superior si prefieres ejecutarlo fuera del contenedor (`python3 --version`).

**Hardware** (mínimo para el entorno de pruebas)
- 1 CPU, 1 GB de RAM libres y 1 GB de disco para la imagen del contenedor.

**Tiempo estimado**: 5-10 minutos la primera vez (incluye descargar `python:3.12-slim` e instalar
`typer` y `pytest`).

## Entorno de pruebas
Todo lo que sale en el vídeo se probó **en un contenedor limpio**, y aquí tienes ese mismo entorno
para repetirlo tú. No hay nada que instalar en tu sistema: la máquina de pruebas se describe en un
fichero y se construye con una orden.

**Ficheros que forman el entorno:**
- `entorno/Dockerfile` — imagen base `python:3.12-slim` y las dos dependencias con la versión fijada
  (`typer==0.29.3`, `pytest==9.2.0`, las mismas del vídeo).
- `pruebas/pruebas.sh` — construye esa máquina y ejecuta la demo dentro, en limpio. Es la prueba que
  pasó el material antes de publicarse.

**Paso 1 — construir la máquina** (una sola vez):
```bash
docker build -t repro-cli-de-gastos-sin-categorias-fantasma:local entorno
```

**Paso 2 — ejecutar la demo dentro**, sin privilegios de root y con esta carpeta montada en
**solo lectura** (el script trabaja sobre una copia en `/tmp`):
```bash
docker run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp -v "$PWD:/trabajo:ro" \
  repro-cli-de-gastos-sin-categorias-fantasma:local \
  bash -lc "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
```

**Paso 3 — o las dos cosas de una vez** con el script que usamos nosotros:
```bash
bash pruebas/pruebas.sh
```

**Por qué así:** el contenedor no lleva nada tuyo dentro, la carpeta entra montada como solo-lectura y
la copia de trabajo se hace en `/tmp`. Si funciona ahí, funciona en tu máquina.

## Pasos
1. Entra en esta carpeta:
   ```bash
   cd cli-de-gastos-sin-categorias-fantasma
   ```
2. Si ya tienes `typer` en tu Python, no hace falta contenedor:
   ```bash
   pip install "typer" pytest
   ```
3. Ejecuta la demo (dentro del contenedor del paso 2, o en tu máquina):
   ```bash
   bash demo.sh
   ```

Los seis bloques de `demo.sh` son los seis del vídeo, en el mismo orden: el resultado, el script de
antes aceptando la categoría fantasma, Typer rechazándola, la regla propia (importe cero), la ayuda y
las pruebas.

## Qué hace cada fichero
| Fichero | Para qué sirve |
|---|---|
| `scripts/gastos.py` | El CLI con Typer: enum de categorías, `add` y `resumen`. Es el del vídeo. |
| `scripts/gastos_viejo.py` | La versión anterior con argparse, sin validar la categoría. Sirve para comparar. |
| `scripts/test_gastos.py` | Las dos pruebas con `CliRunner`, sin abrir una terminal. |
| `demo.sh` | Los comandos del vídeo, en el mismo orden. Es el material en sí. |
| `entorno/Dockerfile` | La máquina donde se prueba: imagen base y dependencias con versión fijada. |
| `pruebas/pruebas.sh` | Construye ese entorno y ejecuta la demo en limpio. |
| `material.json` | La ficha del índice del repositorio: título, fecha y si pide claves. |
| `.env.example` | Documenta la única variable de los comandos (`HOME`, opcional). El material no necesita claves: no hay nada secreto que rellenar. |
| `README.md` | Esto: el problema, los pasos, el entorno y el resultado esperado. |

### Qué hace cada script, paso a paso
- **`scripts/gastos.py`** — define `Categoria` como un enum de tres valores y dos comandos: `add`
  (apunta un gasto) y `resumen` (total por categoría). El importe se anota como `float` y la categoría
  como el enum: de ahí salen la conversión, la validación y la ayuda. La única regla propia es una
  línea: si el importe no es mayor que cero, `typer.BadParameter`.
- **`scripts/gastos_viejo.py`** — la versión de antes: `argparse`, una opción de texto para la
  categoría y ninguna comprobación. Acepta cualquier palabra, y eso es lo que se demuestra.
- **`scripts/test_gastos.py`** — dos pruebas con `typer.testing.CliRunner`: una comprueba que la
  categoría inválida sale con código 2 y la nombra; la otra, que el resumen imprime el total.
- **`demo.sh`** — no tiene nada de decorativo: es la lista de órdenes del vídeo, en ese orden. Si el
  vídeo hace algo que no está aquí, el material está mal. Se puede leer entero antes de ejecutarlo.
- **`entorno/Dockerfile`** — imagen oficial con versión fijada (nada de `latest`, para que mañana
  funcione igual) y las dependencias con versión exacta. No copia claves ni datos.

## Resultado esperado
Dos gastos y un resumen que cuadra; el script viejo guardando `comdia` en el total; y el nuevo
rechazándola con `Invalid value: el importe tiene que ser mayor que cero` para el importe cero y
`'comdia' is not one of 'comida', 'transporte', 'ocio'` para la categoría, en ambos casos con
**código de salida 2** y sin escribir el fichero. La última línea de la demo lo resume:

```
VERIFICADO: comdia rechazada con codigo 2 y el resumen sigue cuadrando
```

## Coste y credenciales
Nada: el material es gratis y no necesita claves ni cuentas. Solo descarga la imagen base y los dos
paquetes de Python la primera vez.

## Solución de problemas
- **`docker: command not found`** — instala Docker Desktop o el motor de Docker y vuelve al paso 1.
- **La imagen base tarda** — la primera construcción descarga `python:3.12-slim` y los paquetes; es
  normal que tarde un par de minutos.
- **`ModuleNotFoundError: typer`** — estás fuera del contenedor y no instalaste el paquete: `pip
  install "typer"`.
- **`No such option: -5`** — un número negativo por línea de comandos se interpreta como una opción;
  usa el separador `--` (`add -- -5 comida`) o pasa el valor por otro camino.
- **El mensaje de error cambia de texto** — Typer cambia la redacción entre versiones menores; por eso
  el Dockerfile fija `0.29.3`, que es la que sale en el vídeo.
- Sigue con dudas: deja un comentario en el vídeo y lo miro.

## Licencia
MIT — puedes usar, modificar y distribuir este código libremente. Ver `LICENSE` en la raíz del
repositorio.
