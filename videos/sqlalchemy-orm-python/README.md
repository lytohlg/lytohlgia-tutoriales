# Deja de escribir SQL a mano con SQLAlchemy

> Material del vídeo **Deja de escribir SQL a mano con SQLAlchemy** del canal [@lytohlgIA](https://www.youtube.com/@lytohlgIA).
> Aquí está exactamente lo que se ejecuta en el vídeo, listo para que lo reproduzcas tú.

## El problema

Un cliente se llama **O'Brien** y el informe de ventas revienta. No es un nombre raro: es un
apóstrofo que se cuela dentro de la consulta y la parte en dos.

```
SQL: SELECT id, nombre, ciudad FROM clientes WHERE nombre = 'Luis O'Brien'
   ERROR: near "Brien": syntax error
```

Y lo mismo que rompe un apellido, cuando el valor llega de un formulario, puede hacer algo peor:
`' OR '1'='1` en el campo de búsqueda no busca nada, **devuelve la tabla entera**. Eso es una
inyección de SQL, y no hace falta ser un atacante para provocarla: basta un apellido con apóstrofo.

La causa es siempre la misma: **el dato y la orden viajan en el mismo texto**. Mientras sigan
pegados, cada valor raro es un error de sintaxis y cada valor malicioso es una orden.

## Qué vas a conseguir

Describir las tablas como clases de Python una sola vez y hacer las consultas sin escribir SQL, con
los valores viajando **aparte** de la consulta: el apóstrofo deja de romper nada y un intento de
inyección devuelve cero filas en vez de la tabla entera. Todo sobre un solo fichero SQLite, sin
servidor y sin instalar nada más que una librería.

## Requisitos

**Software**
- Sistema: Linux, macOS o Windows con WSL2 (los comandos son de shell).
- Docker instalado (`docker --version`, versión 20.10 o superior) — si no lo tienes:
  https://docs.docker.com/get-docker/
- Python 3.12 o superior (`python3 --version`).

**Hardware** (mínimo para el entorno de pruebas)
- 2 GB de RAM libres, 1 CPU y 1 GB de disco libre para la imagen del contenedor.
- Con menos va igual, pero lento: la prueba se hizo en un contenedor de 1 CPU.

**Tiempo estimado**: 10 minutos la primera vez (incluye descargar la imagen base).

## Entorno de pruebas

Todo lo que sale en el vídeo se probó **en un contenedor limpio**, y aquí tienes ese mismo entorno
para repetirlo tú. No hay nada que instalar en tu sistema: la máquina de pruebas se describe en un
fichero y se construye con una orden.

**Ficheros que forman el entorno** (los tres van en esta carpeta, no hay más):
- `entorno/Dockerfile` — describe la máquina: imagen base y dependencias con la versión fijada
  (`sqlalchemy==2.0.44`).
- `pruebas/pruebas.sh` — construye esa máquina y ejecuta la demo dentro, en limpio. Es la prueba que
  pasó el material antes de publicarse.
- `.env.example` — plantilla de las claves que necesite el material. Este no necesita ninguna; el
  fichero se deja por coherencia del repositorio y lo explica abajo.

**Paso 1 — construir la máquina** (una sola vez; tarda un par de minutos la primera vez porque
descarga la imagen base):
```bash
docker --context default build -t repro-sqlalchemy-orm-python:local entorno
```

**Paso 2 — ejecutar la demo dentro**, sin privilegios de root y con esta carpeta montada en
**solo lectura** (el script no puede tocar tus ficheros originales: trabaja sobre una copia en
`/tmp`):
```bash
docker --context default run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp -v "$PWD:/trabajo:ro" repro-sqlalchemy-orm-python:local bash -lc "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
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
contenedor no dependa de nada de fuera.

## Pasos

1. Copia esta carpeta a tu máquina y entra en ella:
   ```bash
   cd sqlalchemy-orm-python
   ```
2. Ejecuta la demo (dentro del contenedor del paso 2; en tu máquina es lo mismo):
   ```bash
   bash demo.sh
   ```
   No hay `.env` que rellenar: este material no usa ninguna clave ni ningún servicio de pago.

## Qué hace cada fichero

| Fichero | Para qué sirve |
|---|---|
| `demo.sh` | Los comandos del vídeo, en el mismo orden. Es el material en sí. |
| `sql_a_mano.py` | El punto de partida: el mismo trabajo con el SQL escrito dentro de cadenas. Rompe con O'Brien y la inyección devuelve la tabla entera. |
| `modelo.py` | Las tablas como clases de Python: `Cliente`, `Pedido` y la relación entre los dos. Ni una línea de SQL. |
| `con_orm.py` | Crea las tablas desde las clases, inserta los datos y consulta. Con `echo=True` se ve el SQL que SQLAlchemy genera. |
| `seguro.py` | Los dos casos que rompían: el apóstrofo (1 fila, la correcta) y el intento de inyección (0 filas). |
| `relacion.py` | Los pedidos de cada cliente y el total por cliente: el JOIN lo escribe SQLAlchemy a partir de la relación. |
| `transaccion.py` | Un cobro que falla a mitad: el pedido no queda a medias (rollback de verdad). |
| `limite.py` | El límite honesto: añadir una columna NO se hace con `create_all`; eso es una migración. |
| `ver_version.py` | Imprime la versión de SQLAlchemy instalada y hace una consulta a la base. |
| `preparar.py` | Deja la base en un estado conocido (3 clientes, 4 pedidos) antes de cada prueba. |
| `ver_sql.py` | El DDL exacto que SQLAlchemy compila desde las clases: el `CREATE TABLE` real, sin transcribirlo a mano. |
| `n_mas_uno.py` | Cuenta las consultas que viajan a la base: carga perezosa (1 + 1 por cliente) frente a `selectinload`. |
| `actualizar.py` | Cambiar un atributo y confirmar: el `UPDATE` lo escribe la librería, con el `id` de esa fila. |
| `sql_suelto.py` | Seguir escribiendo SQL con `text()`: incluso así, los valores viajan como parámetros y la inyección no cuela. |
| `entorno/Dockerfile` | La máquina donde se prueba: imagen base y dependencias con versiones fijadas. |
| `pruebas/pruebas.sh` | Construye ese entorno y ejecuta la demo en limpio. Es la prueba real previa a publicar. |
| `.env.example` | Plantilla de las claves que necesita el material (ninguna, en este caso). |
| `.gitignore` | Deja fuera del repositorio lo que se genera al ejecutar (`*.db`, `__pycache__`) y el `.env` con claves. |
| `material.json` | La ficha del índice del repositorio: título, fecha, enlace al vídeo y si pide claves. |
| `README.md` | Esto: el problema, los pasos, el entorno de pruebas y el resultado esperado. |

### Qué hace cada script, paso a paso

- **`sql_a_mano.py`** — el «antes». Abre un SQLite con `sqlite3`, crea la tabla y pega cada valor
  dentro de la consulta con un f-string. Sirve para ver los tres fallos con los ojos: el apellido con
  apóstrofo rompe el `INSERT`, el mismo apellido rompe el `SELECT`, y `' OR '1'='1` devuelve toda la
  tabla. No hay nada teatral: si lo ejecutas, falla igual.
- **`modelo.py`** — el «después». Tres cosas: `Base` (el registro de tablas), las clases `Cliente` y
  `Pedido` con sus columnas tipadas, y `relationship()`, que declara la relación una vez. La función
  `crear_motor()` devuelve el objeto que habla con la base; en este material, un fichero SQLite.
- **`con_orm.py`** — `Base.metadata.create_all(motor)` crea las tablas que falten, `Session` agrupa
  las operaciones y `commit()` confirma. Después, `select(Cliente).where(...)` y `func.count()`. Las
  inserciones van sin ruido y el `echo` se enciende justo antes de las consultas: ahí se ve
  `WHERE clientes.nombre = ?` con el valor aparte.
- **`ver_sql.py`** — compila el `CREATE TABLE` real desde el modelo con `CreateTable`. No es una
  transcripción a mano: es el DDL que SQLAlchemy genera, con la clave primaria y la clave foránea.
- **`seguro.py`** — la prueba de fuego. Busca `Luis O'Brien` (1 fila) y `' OR '1'='1` (0 filas). En
  la salida con `echo` se ve que el valor viaja como parámetro, no dentro del texto de la consulta.
- **`relacion.py`** — primero recorre `cliente.pedidos` (la relación declarada en el modelo, sin
  escribir JOIN); después hace el total por cliente con `select(...).join(Pedido).group_by(...)`, y en
  esa segunda sesión el `echo` está encendido: aparece el `JOIN ... ON clientes.id = pedidos.cliente_id`.
- **`n_mas_uno.py`** — cuenta las consultas que llegan a la base con un contador en
  `before_cursor_execute`. Recorrer 3 clientes con carga perezosa son 4 consultas; con
  `selectinload(Cliente.pedidos)`, 2. Es el problema que aparece cuando el código ya funciona.
- **`actualizar.py`** — cambia el importe de un pedido y hace `commit()` sin escribir ningún `UPDATE`:
  el `echo` enseña el `UPDATE pedidos SET importe=? WHERE pedidos.id = ?` que genera la librería, con
  el `id` de esa fila.
- **`transaccion.py`** — abre una sesión, añade un pedido de 999, hace `flush()` (ya está en la
  transacción) y lanza un error a propósito. La sesión se cierra sin `commit()`: `pedidos después`
  vuelve a 4. Sin el `try/except`, el `with` hace rollback igual.
- **`sql_suelto.py`** — demuestra que no hay que reescribir nada: con `text()` sigues escribiendo tu
  SQL, pero los valores van con nombre (`:ciudad`) y viajan aparte. La inyección de antes devuelve 0.
- **`limite.py`** — declara la MISMA tabla con una columna `email` nueva y llama a `create_all()`.
  Termina «sin error» y la columna no está: `create_all` crea lo que no existe, no cambia lo que ya
  existe. Al leerla salta `no such column: clientes.email`. Cambiar una tabla ya creada es una
  migración (Alembic), y eso es otro trabajo.
- **`ver_version.py`** — comprueba que la instalación es la que crees (`SQLAlchemy 2.0.44`) y hace una
  consulta a la base que ya existe, para que el «funciona» no sea una impresión.

## Resultado esperado

Salida real de `bash demo.sh` en el contenedor limpio (recortada a lo que importa; las líneas
`INFO sqlalchemy.engine.Engine ...` son las consultas que imprime `echo=True`):

```
== 1. Insertar pegando el valor dentro de la consulta ==
SQL: INSERT INTO clientes (nombre, ciudad) VALUES ('Luis O'Brien', 'Dublín')
   ERROR: near "Brien": syntax error -> este cliente NO se guarda

== 3. Buscar el apellido con apóstrofo ==
SQL: SELECT id, nombre, ciudad FROM clientes WHERE nombre = 'Luis O'Brien'
   ERROR: near "Brien": syntax error

== 4. Y ahora lo que puede escribir alguien en un formulario ==
SQL: SELECT id, nombre, ciudad FROM clientes WHERE nombre = '' OR '1'='1'
filas devueltas: 2
   -> no ha buscado un nombre: ha devuelto TODA la tabla
```

Y con el ORM, el mismo trabajo:

```
== buscando: "Luis O'Brien" ==
SELECT clientes.id, clientes.nombre, clientes.ciudad FROM clientes WHERE clientes.nombre = ?
("Luis O'Brien",)
filas: [(2, "Luis O'Brien")]

== buscando: "' OR '1'='1" ==
SELECT clientes.id, clientes.nombre, clientes.ciudad FROM clientes WHERE clientes.nombre = ?
("' OR '1'='1",)
filas: []
```

```
== el total por cliente, sumado por la base de datos ==
SELECT clientes.nombre, count(pedidos.id) AS count_1, sum(pedidos.importe) AS sum_1
FROM clientes JOIN pedidos ON clientes.id = pedidos.cliente_id GROUP BY clientes.id ORDER BY clientes.nombre
Ana Torres     2 pedidos    64.90 EUR
Luis O'Brien   1 pedidos   120.50 EUR
Marta Ruiz     1 pedidos     7.25 EUR

== 5. Una transacción: si el cobro falla, el pedido no queda a medias ==
pedidos antes: 4
dentro de la transacción: 5 pedidos (el 999 ya está puesto)
ERROR: el cobro ha fallado: se cancela el pedido
   -> la sesión se cierra sin confirmar: eso es un rollback
pedidos después: 4

== 6. El límite: añadir una columna NO se hace con create_all (eso es una migración) ==
create_all ha terminado sin error
columnas REALES en la tabla: ['id', 'nombre', 'ciudad']
OperationalError: (sqlite3.OperationalError) no such column: clientes.email

== 7. Lo que ha quedado en disco: un solo fichero SQLite ==
-rw-r--r-- 1 1000 1000 12K tienda.db
SQLAlchemy 2.0.44
clientes en la base: ['Ana Torres', "Luis O'Brien", 'Marta Ruiz']
```

La prueba de que la demo se ejecutó de verdad antes de publicar: `pruebas/pruebas.sh` la corre en un
contenedor limpio y compara la salida con la esperada (`pedidos después: 4`).

## Límites (lo que este material NO hace)

- **No cambia tablas que ya existen.** `create_all` crea lo que falta; si añades una columna a una
  tabla ya creada, no aparece. Para eso están las migraciones (Alembic).
- **No optimiza tus consultas.** Escribe SQL razonable, pero un índice que falta sigue faltando.
- **No es una base de datos.** SQLAlchemy traduce a SQL; el motor (SQLite aquí, PostgreSQL en
  producción) sigue siendo el que guarda y busca.
- **La comodidad tiene un precio**: para operaciones masivas, SQL a mano bien escrito puede ser más
  directo. El ORM brilla cuando hay muchas tablas relacionadas y el código cambia.

## Coste y credenciales

Nada: todo lo que hace este material es gratis y no necesita claves. SQLAlchemy es software libre
(licencia MIT), SQLite viene incluido con Python y los datos son inventados.

## Solución de problemas

- **«command not found: docker»**: te falta Docker; instálalo y vuelve a empezar.
- **«ModuleNotFoundError: No module named 'sqlalchemy'»**: estás ejecutando `demo.sh` fuera del
  contenedor del paso 2. O usas el contenedor, o instalas con `pip install sqlalchemy==2.0.44`.
- **`no such column: clientes.email`**: es lo esperado en el paso 6. No es un fallo del material: es
  el límite que el vídeo explica.
- **Error de permisos al escribir `tienda.db`**: ejecuta desde tu carpeta de usuario, no desde una
  ruta del sistema.
- Sigue con dudas: deja un comentario en el vídeo y lo miro.

## Licencia

MIT — puedes usar, modificar y distribuir este código libremente. Ver `LICENSE` en la raíz del
repositorio.
