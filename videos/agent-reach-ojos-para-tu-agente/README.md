# Dale ojos a tu agente de IA con Agent Reach: GitHub, YouTube y webs sin APIs

> Material del vídeo **Dale ojos a tu agente de IA con Agent Reach: GitHub, YouTube y webs sin APIs** del canal [@lytohlgIA](https://www.youtube.com/@lytohlgIA).
> Aquí está exactamente lo que se ejecuta en el vídeo, listo para que lo reproduzcas tú.

## El problema
Un agente de IA no puede leer internet por su cuenta. Le pasas un enlace y te devuelve el aviso de
cookies, el menú y el pie de página; un vídeo de YouTube no es texto; y un repositorio es una página
con pestañas. La salida habitual es copiar y pegar a mano, o mandarle capturas para que adivine.

A quién le duele: a quien construye asistentes o automatizaciones y descubre que la parte difícil no
es el modelo, es conseguir el texto. Y cuesta horas: cada fuente nueva es un scraper nuevo, con sus
claves, sus cuotas y su mantenimiento.

## Qué vas a conseguir
Leer GitHub, YouTube y webs como texto estructurado desde la terminal, sin APIs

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
- `entorno/Dockerfile` — describe la máquina: imagen base y dependencias con la versión fijada.
- `pruebas/pruebas.sh` — construye esa máquina y ejecuta la demo dentro, en limpio. Es la prueba que
  pasó el material antes de publicarse.
- `.env.example` — plantilla de las claves que necesite el material. Se copia a `.env` (que **no**
  se sube nunca al repositorio).

No usamos `docker-compose`: para un contenedor que ejecuta un comando no hace falta, y el Dockerfile
es el punto de partida si algún día hiciera falta más de uno (basta con `docker compose up`).

**Paso 1 — construir la máquina** (una sola vez; tarda un par de minutos la primera vez porque
descarga la imagen base):
```bash
docker --context default build -t repro-agent-reach-ojos-para-tu-agente:local entorno
```

**Paso 2 — ejecutar la demo dentro**, sin privilegios de root y con esta carpeta montada en
**solo lectura** (el script no puede tocar tus ficheros originales: trabaja sobre una copia en
`/tmp`):
```bash
docker --context default run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp -v "$PWD:/trabajo:ro" repro-agent-reach-ojos-para-tu-agente:local bash -lc "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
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
   cd agent-reach-ojos-para-tu-agente
   ```
2. Este material no usa claves: no hay `.env` que rellenar. Si quieres usar la herramienta fuera del
   contenedor, instálala con el ZIP oficial del release (en PyPI hay un `agent-reach` 0.1.0 que **no**
   es este proyecto):
   ```bash
   pip install "https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip"
   ```
3. Ejecuta la demo (dentro del contenedor del paso 2 de la sección anterior):
   ```bash
   bash demo.sh
   ```

## Qué hace cada fichero
| Fichero | Para qué sirve |
|---|---|
| `demo.sh` | Los comandos del vídeo, en el mismo orden. Es el material en sí. |
| `scripts/agente.py` | Las 15 líneas que convierten la CLI en contexto para un agente: lee una lista de URLs y resume canal, título y texto útil de cada una. |
| `entrada/urls.txt` | Las tres URLs de la demo (GitHub, YouTube, python.org), una por línea. |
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

## El script de 15 líneas (la parte que importa si tienes un agente)
`agent-reach` da texto; el agente necesita contexto. `scripts/agente.py` es el lazo mínimo:
por cada URL de `entrada/urls.txt` ejecuta `agent-reach read`, parsea el JSON e imprime el canal
elegido, el título y cuántos caracteres de texto útil hay. Sin claves, sin SDK, sin framework:

```bash
python3 scripts/agente.py entrada/urls.txt
```

Salida real del vídeo: GitHub → 1.800 caracteres de texto, YouTube → 20.500, python.org → una ficha
con título y metadatos. Eso es lo que se le pasa al modelo como contexto.

## Límites que se ven en el vídeo (y no se esconden)
- **YouTube**: `youtube read` devuelve metadatos y descripción, **no la transcripción del audio**.
  En el vídeo se dice tal cual.
- **X/Twitter**: el canal está marcado como *experimental* y sin sesión devuelve error con pista
  (`NEED_SETUP`). Se muestra el error real, no se simula un éxito.
- **Subtítulos de YouTube**: se pidieron y respondieron `429` (límite de la plataforma). No se
  presenta como función que funcione.
- **`bilibili`** aparece como `needs_setup`: requiere configuración propia.
- Los canales `github`, `youtube`, `v2ex` y `web` funcionaron sin credenciales; `doctor --text` es la
  orden que te dice en qué estado está cada uno en **tu** máquina.

## Resultado esperado
Cada orden devuelve un JSON con `"ok": true`, la acción y el resultado (título, autor, fecha y texto).
Lo que tienes que ver al final: un bloque por URL con el canal elegido, el título y el número de
caracteres de texto útil.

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
