# Tu CSV de 12.000 filas, consultado con SQL: sqlite-utils

> Material del vídeo **Tu CSV de 12.000 filas, consultado con SQL: sqlite-utils** del canal [@lytohlgIA](https://www.youtube.com/@lytohlgIA).
> Aquí está exactamente lo que se ejecuta en el vídeo, listo para que lo reproduzcas tú.

## El problema que resuelve

Cada semana llega un CSV de miles de filas —las ventas, el inventario, el log— y para cruzarlo o
sacar totales acabas en Excel: con 50.000 filas se arrastra, las fórmulas se rompen al copiar la hoja
y al día siguiente nadie sabe qué se hizo.

## Qué vas a conseguir

Cargar cualquier CSV en una base de datos SQLite con un comando, consultarlo con SQL desde la
terminal, cruzar dos ficheros sin montar un proyecto y conservar los tipos que te importan (un código
que empieza por ceros).

## Requisitos

**Software**
- Sistema: Linux, macOS o Windows con WSL2 (los comandos son de shell).
- Docker instalado (`docker --version`, versión 20.10 o superior) — si no lo tienes:
  https://docs.docker.com/get-docker/
- Nada más: `sqlite-utils` se instala dentro de la imagen, con la versión fijada.

**Hardware** (mínimo para el entorno de pruebas)
- 2 GB de RAM libres, 1 CPU y 1 GB de disco libre para la imagen del contenedor.

**Tiempo estimado**: 5 minutos la primera vez (incluye descargar la imagen base).

## Los datos del vídeo son inventados

`scripts/00_datos.py` genera `ventas.csv` (12.000 filas) y `clientes.csv` (400 filas) con una
**semilla fija** (`20261207`). Nombres, ciudades y códigos son ficticios: ninguna fila corresponde a
una persona o empresa real. Se regeneran en cada ejecución, así que salen siempre las mismas cifras
que en el vídeo.

## Entorno de pruebas

Todo lo que sale en el vídeo se probó **en un contenedor limpio**, y aquí tienes ese mismo entorno
para repetirlo tú.

Paso 1 — construir la máquina (una sola vez; la primera vez descarga la imagen base):
```bash
docker build -t repro-sqlite-utils-csv:local entorno
```

Paso 2 — ejecutar la demo dentro, con esta carpeta montada en solo lectura (el script trabaja sobre
una copia en `/tmp`):
```bash
docker run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp -v "$PWD:/trabajo:ro" \
  repro-sqlite-utils-csv:local bash -lc \
  "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
```

Paso 3 — o las dos cosas de una vez, con el script que usamos nosotros, que además comprueba que la
salida es la esperada:
```bash
bash pruebas/pruebas.sh
```

Por qué así: el contenedor no lleva nada tuyo dentro, la carpeta entra montada como solo-lectura y la
copia de trabajo se hace en `/tmp`. Si funciona ahí, funciona en tu máquina.

## Pasos

1. Copia esta carpeta a tu máquina y entra en ella:
   ```bash
   cd sqlite-utils-csv-a-sql
   ```
2. Este material no pide credenciales ni claves de ningún tipo.
3. Ejecuta la demo (dentro del contenedor del paso 2; en tu máquina es lo mismo):
   ```bash
   bash demo.sh
   ```

## Qué hace cada fichero

| Fichero | Para qué sirve |
|---|---|
| `demo.sh` | Los comandos del vídeo, en el mismo orden. Es el material en sí. |
| `scripts/00_datos.py` | Genera los dos CSV sintéticos con semilla fija. |
| `entorno/Dockerfile` | La máquina donde se prueba: `python:3.12-slim` + `sqlite-utils==4.2.2`. |
| `pruebas/pruebas.sh` | Construye ese entorno y ejecuta la demo en limpio. La prueba previa a publicar. |
| `material.json` | La ficha del índice del repositorio: título, fecha y si pide claves. |
| `.env.example` | Recordatorio de que aquí no hay ninguna clave que rellenar. |
| `README.md` | Esto: los pasos, el entorno de pruebas y la salida real. |

Qué hace cada paso de `demo.sh`:

- **[0] Datos** — genera los CSV. Los datos no vienen de fuera: se fabrican en local y se dice en pantalla.
- **[1] El CSV** — `wc -l` y `head` para saber qué hay antes de cargar nada.
- **[2] La carga** — `sqlite-utils insert ventas.db ventas ventas.csv --csv`: un comando, una tabla.
- **[3] El esquema** — lo que la herramienta decidió por ti: cabecera como columnas, tipos inferidos.
- **[4] Las consultas** — `group by` por mes y por producto.
- **[5] Cruzar dos CSV** — `sqlite-utils memory` carga los dos ficheros en RAM y hace el `join` sin
  crear ninguna base de datos.
- **[6] Buscar texto** — `enable-fts` + `search`: índice de texto completo sobre una columna.
- **[7] El índice** — `explain query plan` antes y después de `create-index`.
- **[8] El límite** — el código `007` entra como `7`; con `--type codigo text` se conserva.

## Resultado esperado

Salida real de `bash pruebas/pruebas.sh` en un contenedor limpio (no es una promesa, es la última
ejecución):

```
[1/3] Construyendo el entorno desde entorno/Dockerfile ...
sha256:1c34d422ac4003516f4e1ca5e62e9056d8ab4376f73dc6455a6d071af1f957b7
[2/3] Ejecutando la demo en un contenedor limpio ...
[3/3] Comprobando la salida ...
  ok    el CSV tiene 12.001 líneas (12.000 + cabecera)
  ok    el esquema se ha creado
  ok    el plan inicial recorre la tabla entera
  ok    el índice cambia el plan
  ok    el código con ceros se conserva con --type codigo text

✔ Prueba terminada sin errores: 5 de 5 comprobaciones.
```

Y dentro de la demo, los hitos con sus cifras reales:

```
[0] los datos (sintéticos, semilla fija)
ventas.csv    : 12000 filas de datos (+1 cabecera)
rango de fechas: 2026-01-01 -> 2026-12-06

[2] un comando: CSV -> tabla en ventas.db
[{"filas": 12000}]

[3] el esquema: qué tipos ha inferido
CREATE TABLE "ventas" (
   "id" INTEGER, "fecha" TEXT, "producto" TEXT,
   "unidades" INTEGER, "precio" REAL, "codigo" INTEGER, "cliente_id" INTEGER
)

[4] las preguntas que se hacen de verdad
[{"m": "2026-01", "t": 92175.4}, {"m": "2026-02", "t": 85570.5}, {"m": "2026-03", "t": 90425.4}]
[{"producto": "Webcam", "u": 2966}, {"producto": "Ratón", "u": 2917}, {"producto": "Auriculares", "u": 2890}]

[5] cruzar dos CSV sin crear base de datos
[{"ciudad": "Zaragoza", "t": 165248.5}, {"ciudad": "Málaga", "t": 156612.1}, {"ciudad": "Bilbao", "t": 139255.9}]

[7] por qué un índice cambia el plan de la consulta
[{"detail": "SCAN ventas"}]
[{"detail": "SEARCH ventas USING INDEX idx_ventas_producto (producto=?)"}]

[8] el límite: 007 entra como 7 (inferencia de tipos)
[{"codigo": 7}]
[{"codigo": "007"}]
```

## Coste / credenciales

- **Coste**: cero. Todo es software libre y los datos se generan en local.
- **Credenciales**: ninguna. No hay claves, ni tokens, ni cuentas.
- La primera construcción necesita red para descargar `python:3.12-slim` y `sqlite-utils==4.2.2`;
  después puedes trabajar sin conexión.

## Solución de problemas

- **`docker: command not found`**: instala Docker (enlace en Requisitos) y vuelve a empezar.
- **Error de permisos al montar**: ejecuta desde tu carpeta de usuario, no desde rutas del sistema.
- **`pip install` falla al construir**: comprueba la conexión; una red corporativa puede bloquear PyPI.
- **Los resultados no coinciden con el vídeo**: comprueba la versión (`sqlite-utils --version` debe
  ser 4.2.2). Otra versión puede cambiar nombres de opciones.
- Sigue con dudas: deja un comentario en el vídeo y lo miro.

## Licencia

MIT — puedes usar, modificar y distribuir este código libremente. Ver `LICENSE` en la raíz del
repositorio.
