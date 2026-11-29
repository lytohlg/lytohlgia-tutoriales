# Leer y editar tu proyecto de DaVinci Resolve sin abrirlo (davinci-resolve-mcp)

> Material del vídeo **Leer y editar tu proyecto de DaVinci Resolve sin abrirlo (davinci-resolve-mcp)** del canal [@lytohlgIA](https://www.youtube.com/@lytohlgIA).
> Aquí está exactamente lo que se ejecuta en el vídeo, listo para que lo reproduzcas tú.

## El problema
Un cliente escribe: «¿qué planos cambiaron de color respecto a la versión que aprobaste ayer?». La forma
habitual de responder es abrir el proyecto en DaVinci Resolve y comparar plano por plano con la versión
anterior. Con dos proyectos, una tarde; con veinte, no se hace.

## Qué vas a conseguir
Responder esa pregunta sin abrir el programa: comparar dos versiones del mismo proyecto `.drp` desde la
terminal y ver qué plano cambió de grado, con el hash antes y después. Y escribir: leer un grado de un
proyecto e inyectarlo en otro fichero.

Lo que **no** consigue (y el vídeo lo dice): el `.drp` generado no se ha abierto dentro de Resolve, y la
mitad del servidor que controla Resolve *en vivo* necesita Resolve Studio, GPU y scripting activado.

## Requisitos
**Software**
- Sistema: Linux, macOS o Windows con WSL2 (los comandos son de shell).
- Docker instalado (`docker --version`, versión 20.10 o superior) — si no lo tienes:
  https://docs.docker.com/get-docker/
- Python 3.8 o superior (`python3 --version`) — el cliente usa solo la biblioteca estándar.
- `unzip`, `ffmpeg` y `node` 20 o superior: los instala el `entorno/Dockerfile`, no hace falta en tu máquina.

**Hardware** (mínimo para el entorno de pruebas)
- 2 GB de RAM libres, 1 CPU y 2 GB de disco libre para la imagen del contenedor (base + dependencias).
- La prueba se hizo en un contenedor de 1 CPU y 2 GB: `npm install` tarda unos minutos.

**Tiempo estimado**: 10-15 minutos la primera vez (incluye descargar la imagen base y las
dependencias del servidor).


## Entorno de pruebas
Todo lo que sale en el vídeo se probó **en un contenedor limpio**, y aquí tienes ese mismo entorno
para repetirlo tú. No hay nada que instalar en tu sistema: la máquina de pruebas se describe en un
fichero y se construye con una orden.

**Ficheros que forman el entorno:**
- `entorno/Dockerfile` — describe la máquina: `node:20-slim`, `python3`, `unzip`, `ffmpeg`, `git` y el
  servidor MCP clonado desde GitHub con el **commit fijado** (`98e7bcc1`), más `npm install --omit=optional`.
- `pruebas/pruebas.sh` — construye esa máquina y ejecuta la demo dentro, en limpio. Es la prueba que
  pasó el material antes de publicarse.
- `demo.sh` — los comandos del vídeo, en el mismo orden, más un paso 0 que fabrica los dos ficheros de
  entrada (ver abajo).
- `scripts/cliente_mcp.py` — el cliente MCP: JSON-RPC 2.0 por stdin/stdout, biblioteca estándar,
  sin dependencias. Toma la ruta del servidor de `$REPO` (por defecto `/opt/repo`).

**De dónde salen los `.drp` y el grado.** En el vídeo los dos ficheros de entrada ya existían en el
disco, y el grado era una exportación de un proyecto real. Este paquete **no lleva binarios dentro**:
el paso 0 de `demo.sh` parte del proyecto de ejemplo que el propio repositorio trae
(`vendor/drp-format/__tests__/fixtures/p0-3-session30-empty-effectfilters.drp`), copia una versión y a
la otra le inyecta un grado de los fixtures públicos del repositorio
(`vendor/drx-codec/__tests__/fixtures/p5-1-node-with-lut.drx`). Es el mismo plano y el mismo «antes»
que en el vídeo; lo que cambia es el grado inyectado, y por eso el «después» y el número de parámetros
no coinciden con los del vídeo (el del vídeo tenía 50 parámetros entre Primary, PowerWindow y Offset;
el fixture público trae 1 nodo Primary con 2 parámetros explícitos). La operación —leer el grado,
inyectarlo y ver el hash cambiar— es exactamente la misma.

Este material **no pide claves**, así que no hay `.env.example`: no hay nada que rellenar.

No usamos `docker-compose`: para un contenedor que ejecuta un comando no hace falta, y el Dockerfile
es el punto de partida si algún día hiciera falta más de uno (basta con `docker compose up`).

**Paso 1 — construir la máquina** (una sola vez; tarda un par de minutos la primera vez porque
descarga la imagen base):
```bash
docker --context default build -t repro-davinci-resolve-sin-abrirlo:local entorno
```

**Paso 2 — ejecutar la demo dentro**, sin privilegios de root y con esta carpeta montada en
**solo lectura** (el script no puede tocar tus ficheros originales: trabaja sobre una copia en
`/tmp`):
```bash
docker --context default run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp -v "$PWD:/trabajo:ro" repro-davinci-resolve-sin-abrirlo:local bash -lc "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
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
contenedor no dependa de nada de fuera. El contenedor no lleva credenciales dentro: las claves, si
el material las necesita, entran por variables de entorno.

## Pasos
1. Copia esta carpeta a tu máquina y entra en ella:
   ```bash
   cd davinci-resolve-sin-abrirlo
   ```
2. Construye la máquina de pruebas (una sola vez):
   ```bash
   docker --context default build -t repro-davinci-resolve-sin-abrirlo:local entorno
   ```
3. Ejecuta la demo dentro del contenedor (no necesita claves ni toca nada de fuera):
   ```bash
   bash pruebas/pruebas.sh
   ```
   O paso a paso, dentro del contenedor:
   ```bash
   docker --context default run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp \
     -v "$PWD:/trabajo:ro" repro-davinci-resolve-sin-abrirlo:local bash -lc \
     "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
   ```

Los cuatro pasos que se ven en el vídeo. `demo.sh` los ejecuta sobre los dos `.drp` que él mismo
fabrica en `/tmp` (paso 0), así que las rutas son temporales y distintas en tu máquina:

```bash
# 0) (automático) fabricar los dos ficheros de entrada
#    corte_01.drp = proyecto de ejemplo del repo
#    corte_02.drp = el mismo + un grado inyectado

# 1) El resultado: qué cambió entre dos versiones
python3 scripts/cliente_mcp.py diff $ENT/corte_01.drp $ENT/corte_02.drp

# 2) Por qué se puede: el .drp es un ZIP con XML
unzip -l $ENT/corte_02.drp

# 3) Crear un proyecto desde cero y meter un plano
python3 scripts/cliente_mcp.py crear $TMP/nuevo.drp $ENT/plano_01.mp4

# 4) Leer un grado e inyectarlo en otra versión
python3 scripts/cliente_mcp.py grado $ENT/corte_02.drp
python3 scripts/cliente_mcp.py inyectar $ENT/corte_01.drp $GRADO $TMP/rehecho.drp
python3 scripts/cliente_mcp.py diff $ENT/corte_01.drp $TMP/rehecho.drp
```

## Qué hace cada fichero
| Fichero | Para qué sirve |
|---|---|
| `demo.sh` | Los comandos del vídeo, en el mismo orden, y el paso 0 que fabrica los ficheros de entrada. Es el material en sí. |
| `entorno/Dockerfile` | La máquina donde se prueba: imagen base y dependencias con versiones fijadas. |
| `pruebas/pruebas.sh` | Construye ese entorno y ejecuta la demo en limpio. Es la prueba real previa a publicar. |
| `material.json` | La ficha del índice del repositorio: título, fecha, enlace al vídeo y si pide claves. |
| `README.md` | Esto: los pasos, el entorno de pruebas y el resultado esperado. |

### Qué hace cada script, paso a paso
- **`demo.sh`** — no tiene nada de decorativo: es la lista de órdenes que se ejecutan en el vídeo,
  en ese orden. Si el vídeo hace algo que no está aquí, el material está mal. Se puede leer entero
  antes de ejecutarlo (son pocas líneas) y no pide permisos ni toca ficheros fuera de su carpeta.
- **`entorno/Dockerfile`** — construye la máquina de pruebas. Empieza de una imagen base oficial
  con la versión fijada (nada de `latest`, para que mañana funcione igual), instala lo que el
  material necesita y deja el directorio de trabajo preparado. No copia claves ni tus datos: eso
  entra después, por variables de entorno y solo si tú las pones.
- **`pruebas/pruebas.sh`** — la prueba de verdad, en cuatro pasos: (1) comprueba que Docker
  responde; (2) construye la imagen de `entorno/Dockerfile`; (3) copia la carpeta a un directorio
  temporal dentro del contenedor y ejecuta ahí la demo, con la carpeta original montada en solo
  lectura; (4) compara la salida con la esperada y te dice si cuadra. Si algo falla, para y te dice
  en qué paso. No escribe nada fuera del contenedor.
- **`scripts/cliente_mcp.py`** — el cliente que habla MCP: monta `initialize` + `tools/call` como líneas JSON-RPC y lee la respuesta del servidor. Sin dependencias.

## Resultado esperado

Salida real de la última ejecución (host, commit `98e7bcc1`, 2026-11-29). Las rutas temporales del
contenedor y los tamaños en bytes cambian en tu máquina; los hashes del grado no, porque los ficheros
de entrada son los mismos:

```text
 0. LOS DOS FICHEROS DE ENTRADA (en el video ya existian)
grados leidos        1
planos modificados   1

 1. EL RESULTADO: que cambio entre dos versiones del proyecto
corte_01.drp  ->  corte_02.drp
planos 2 vs 2 · cambios: True
clip añadido  []
clip movido   []
grado cambiado 1
   e986227b  antes 79ac2980a14a  ahora 78494f3f6100

 2. POR QUE SE PUEDE: un .drp es un ZIP con XML dentro
  Length      Date    Time    Name
    34524  2026-07-05 19:28   project.xml
    37924  2026-07-05 19:28   MediaPool/Master/MpFolder.xml
     7070  2026-11-29 18:10   SeqContainer/ddb40374-....xml
     8915  2026-06-19 08:46   Gallery.xml
Gallery.xml
MediaPool
SeqContainer
project.xml
<Name>sample-clip.mp4</Name>

 3. CREAR UN PROYECTO DESDE CERO Y METER UN PLANO
proyecto creado      18390 bytes · timeline 'Entrevista'
plano insertado      ~37 kB · plano_01.mp4

 4. LEER UN GRADO E INYECTARLO EN OTRA VERSION
proyecto             corte_02.drp
planos en timeline   2
planos con grado     1

  plano   e986227b  [la ruta del medio que guarda el propio proyecto]
  nodos   1   parametros decodificados 2
    nodo 1: Primary
  fidelidad  calibrated-subset-only
grados leidos        1
planos modificados   1
corte_01.drp  ->  rehecho.drp
planos 2 vs 2 · cambios: True
grado cambiado 1
   e986227b  antes 79ac2980a14a  ahora 78494f3f6100
VERIFICADO: el mismo plano, con hash de grado distinto antes y despues.
```

El plano `e986227b` y el hash **«antes»** (`79ac2980a14a`) son los mismos que en el vídeo: es el mismo
proyecto de ejemplo que trae el repositorio. El hash «después» no coincide porque en el vídeo se
inyectó una exportación de un grado real (50 parámetros entre Primary, PowerWindow y Offset) y aquí se
inyecta el fixture público del repositorio (1 nodo Primary, 2 parámetros). La operación es idéntica.
Si a ti te sale otro «antes», es que cambió el proyecto de ejemplo del repositorio.

## Coste y credenciales
Nada: todo lo que hace este material es gratis y no necesita claves.

## Solución de problemas
- **«command not found»**: te falta la herramienta del paso 1; instálala y vuelve a empezar.
- **Error de permisos**: ejecuta desde tu carpeta de usuario, no desde rutas del sistema.
- **Falla la descarga**: comprueba tu conexión; si usas una red corporativa, puede bloquear salidas.
- Sigue con dudas: deja un comentario en el vídeo y lo miro.

## Licencia
MIT — puedes usar, modificar y distribuir este código libremente. Ver `LICENSE` en la raíz del
repositorio.
