# Cómo automatizar tus facturas con Odoo y Python

> Material del vídeo **Cómo automatizar tus facturas con Odoo y Python** del canal [@lytohlgIA](https://www.youtube.com/@lytohlgIA).
> Aquí está exactamente lo que se ejecuta en el vídeo, listo para que lo reproduzcas tú.

## El problema

Una panadería recibe los pedidos de sus clientes en un CSV: cliente, correo, producto, cantidad y
precio. Hoy alguien lo pasa a mano al programa de facturación: teclea cliente por cliente, línea por
línea, y suma el IVA con la calculadora. Con tres líneas se tarda un rato; con trescientas, una tarde
entera, y cada tecla es una oportunidad de equivocarse en un precio o en un total.

## Qué vas a conseguir

Meter ese CSV entero en Odoo (un ERP libre) usando el ORM de Python: el programa busca o crea los
clientes, busca o crea los productos, monta los pedidos, deja que el ERP calcule base, IVA y total,
y emite las facturas ya publicadas. Sin teclear nada en la interfaz y sin escribir una línea de SQL:
lo que sale en pantalla lo ha calculado el ERP, y se comprueba después leyendo la base de datos.

## Requisitos

- Docker instalado y funcionando (`docker --version`; cualquiera de los últimos años vale). En Linux,
  macOS o Windows con WSL2. Si no lo tienes: https://docs.docker.com/get-docker/
- 2 GB de RAM, 2 núcleos y unos 4 GB de disco libre.
- No hace falta instalar Python ni PostgreSQL en tu máquina: van dentro del contenedor.

**Tiempo estimado**: 10 minutos la primera vez (descarga la imagen de Odoo y crea la base de datos);
después, un par de minutos por ejecución.

## Entorno de pruebas
Todo lo que sale en el vídeo se probó **en un contenedor limpio**, y aquí tienes ese mismo entorno
para repetirlo tú. No hay nada que instalar en tu sistema: la máquina de pruebas se describe en un
fichero y se construye con una orden.

**Ficheros que forman el entorno** (los tres van en esta carpeta, no hay más):
- `entorno/Dockerfile` — describe la máquina: imagen base y dependencias con la versión fijada.
- `pruebas/pruebas.sh` — construye esa máquina y ejecuta la demo dentro, en limpio. Es la prueba que
  pasó el material antes de publicarse.
- `.env.example` — plantilla de las claves que necesite el material. Se copia a `.env` (que **no**
  se sube nunca al repositorio). Este material no pide ninguna.

No usamos `docker-compose`: para un contenedor que ejecuta un comando no hace falta, y el Dockerfile
es el punto de partida si algún día hiciera falta más de uno (basta con `docker compose up`).

**Paso 1 — construir la máquina** (una sola vez; tarda un par de minutos la primera vez porque
descarga la imagen base):
```bash
docker --context default build -t repro-odoo-facturas-desde-python:local entorno
```

**Paso 2 — ejecutar la demo dentro**, sin privilegios de root y con esta carpeta montada en
**solo lectura** (el script no puede tocar tus ficheros originales: trabaja sobre una copia en
`/tmp`):
```bash
docker --context default run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp -v "$PWD:/trabajo:ro" repro-odoo-facturas-desde-python:local bash -lc "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
```

**Paso 3 — o las dos cosas de una vez** con el script que usamos nosotros, que hace exactamente lo
anterior y además comprueba que la salida es la esperada:
```bash
bash pruebas/pruebas.sh
```

**Por qué así, y no de otra forma:** el contenedor no lleva nada tuyo dentro, la carpeta entra
montada como solo-lectura y la copia de trabajo se hace en `/tmp`. Si funciona ahí, funciona en tu
máquina: lo que falla en limpio es un fallo real, no un resto de tu entorno. El contenedor tiene
red (algunos materiales descargan dependencias al arrancar); lo que **no** tiene son tus datos.

**Detalles de nuestra ejecución, por si tu caso es distinto:** las órdenes de arriba son las mismas
que usamos nosotros, tal cual. El `--context default` fuerza el motor Docker local — útil si tienes
configurado además uno remoto; si en tu equipo solo hay uno, déjalo igual (funciona) o quítalo.
Ejecutamos con el usuario `1000:1000` para no correr como root y con `HOME=/tmp` para que el
contenedor no dependa de nada de fuera. El contenedor no lleva credenciales dentro: este material no
necesita ninguna.

**Hardware que hizo falta** (medido en la máquina de pruebas): 2 GB de RAM, 2 núcleos de CPU y unos
4 GB de disco libre (1,6 GB de imagen y la base de datos temporal). Con menos RAM el arranque de
PostgreSQL y de Odoo se puede quedar corto.

## Pasos
1. Copia esta carpeta a tu máquina y entra en ella:
   ```bash
   cd odoo-facturas-desde-python
   ```
2. Construye la máquina de pruebas (una sola vez):
   ```bash
   docker --context default build -t repro-odoo-facturas-desde-python:local entorno
   ```
3. Ejecuta la demo dentro de esa máquina:
   ```bash
   docker --context default run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp -v "$PWD:/trabajo:ro" repro-odoo-facturas-desde-python:local bash -lc "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
   ```

## Qué hace cada fichero
| Fichero | Para qué sirve |
|---|---|
| `demo.sh` | Los comandos del vídeo, en el mismo orden. Es el material en sí. |
| `preparar_bd.sh` | Deja lista la máquina de pruebas: PostgreSQL vacío y una base de Odoo con ventas. |
| `preparar_empresa.py` | Pone el nombre y el país de la empresa y crea el IVA de venta al 21%. |
| `cargar_pedidos.py` | Lee `datos/pedidos.csv` y crea clientes, productos y pedidos con el ORM. |
| `ver_pedidos.py` | Comprueba lo guardado: con el ORM y con SQL directo sobre PostgreSQL. |
| `facturar_pedidos.py` | Convierte los pedidos confirmados en facturas y las publica. |
| `sql/crear_rol.sql` | Crea el usuario de PostgreSQL con el que se conecta Odoo (idempotente). |
| `sql/listar_bases.sql` | Lista las bases de datos, para no recrear `negocio` si ya existe. |
| `sql/contar_tablas.sql` | Cuenta las tablas de la base: sirve para ver que Odoo se instaló de verdad. |
| `datos/pedidos.csv` | Los pedidos de ejemplo: dos clientes, tres líneas. |
| `entorno/Dockerfile` | La máquina donde se prueba: imagen base y dependencias con versiones fijadas. |
| `pruebas/pruebas.sh` | Construye ese entorno y ejecuta la demo en limpio. Es la prueba real previa a publicar. |
| `.env.example` | Plantilla de las claves que necesita el material (ninguna, en este caso). |
| `material.json` | La ficha del índice del repositorio: título, fecha, enlace al vídeo y si pide claves. |
| `README.md` | Esto: el problema, los pasos, el entorno de pruebas y el resultado esperado. |

### Qué hace cada script, paso a paso
- **`demo.sh`** — no tiene nada de decorativo: es la lista de órdenes que se ejecutan en el vídeo,
  en ese orden. Si el vídeo hace algo que no está aquí, el material está mal. Se puede leer entero
  antes de ejecutarlo (son pocas líneas) y no pide permisos ni toca ficheros fuera de su carpeta.
- **`preparar_bd.sh`** — arranca PostgreSQL con los datos en `/tmp`, crea el usuario `odoo` y crea la
  base `negocio` instalando los módulos de ventas y contabilidad. Es idempotente: si ya está hecho,
  no lo repite.
- **`preparar_empresa.py`** — dentro del ERP: pone país España a la empresa y se asegura de que
  existe el impuesto «IVA 21%». Sin ese impuesto no hay forma de calcular el IVA de una línea.
- **`cargar_pedidos.py`** — el corazón del vídeo: abre el CSV, busca el IVA, y por cada fila busca o
  crea el cliente (por correo), busca o crea el producto (por nombre), crea una línea de pedido y
  confirma los pedidos. Los totales los calcula Odoo al confirmar.
- **`ver_pedidos.py`** — la prueba: lee los pedidos con el ORM y, además, consulta las tablas
  `sale_order` y `sale_order_line` directamente en PostgreSQL. Si los dos caminos cuadran, lo que
  hay en la base es lo que dice el programa.
- **`facturar_pedidos.py`** — coge los pedidos confirmados y pendientes de facturar, crea su factura,
  la publica (Odoo la numera y asienta la contabilidad) e imprime base, IVA y total de cada una.
- **`entorno/Dockerfile`** — construye la máquina de pruebas. Empieza de la imagen oficial de Odoo
  con la versión fijada y añade PostgreSQL 16 en la misma máquina (la imagen de Odoo no trae base de
  datos). No copia claves ni tus datos.
- **`pruebas/pruebas.sh`** — la prueba de verdad: construye la imagen, arranca un contenedor limpio y
  ejecuta la demo ahí, con la carpeta original montada en solo lectura.

## Resultado esperado
```
TOTAL: 1665.44 EUR en 2 pedidos y 3 líneas
Facturado y publicado: 1665.44 EUR
```
Dos pedidos (uno por cliente) y tres líneas (una por fila del CSV), con base 1.376,40 €, IVA 21 %
(289,04 €) y total 1.665,44 €. Los dos pedidos acaban convertidos en dos facturas publicadas.

## Coste y credenciales
Nada: todo lo que hace este material es gratis y no necesita claves.

## Solución de problemas
- **«command not found»**: te falta Docker; instálalo y vuelve a empezar.
- **`permission denied` al arrancar PostgreSQL**: no ejecutes como root; la orden de arriba usa
  `--user 1000:1000` justamente para eso.
- **La base tarda mucho**: la primera vez Odoo crea más de doscientas tablas; es normal que tarde
  un par de minutos.
- **Puerto 5432 ocupado**: esta demo no publica puertos, la base vive dentro del contenedor.
- Sigue con dudas: deja un comentario en el vídeo y lo miro.

## Licencia
MIT — puedes usar, modificar y distribuir este código libremente. Ver `LICENSE` en la raíz del
repositorio.
