# Una clave de API para todos mis agentes, y ninguno la ve (treg)

La misma clave de API pegada en cinco proyectos. Copias en `.env`, en scripts sueltos y en
las instrucciones de un agente. Una tarde entera buscando dónde estaba la que se filtró.

Este paquete reproduce lo que se ve en el vídeo: la clave vive **una sola vez**, cifrada en
la base del registro, y quien la necesita la recibe por el camino, no en su código.

## El problema

- La misma clave repetida en sitios que nadie audita.
- No sé cuántas copias existen ni quién llama con ellas.
- Cada rotación es una cacería a mano.

## Qué es `treg`

`tools-registry` es un registro de herramientas y credenciales con un proxy delante: el
programa que llama no lleva la clave, se la inyecta el proxy al pasar la petición. La clave
se guarda cifrada (Fernet) en la base. Es software libre, se instala con `pip` y se levanta
en local.

## Qué vas a conseguir

Al terminar, en tu máquina:

1. Un registro (`treg`) corriendo en `localhost:18790`, con su base propia.
2. Una clave guardada **una vez** y cifrada en esa base (en la base se ve como `gAAAAA…`).
3. Una herramienta registrada con la regla de inyección.
4. Una llamada `treg call` que llega al servicio con la clave puesta **por el proxy**, sin
   que la clave esté en tu entorno ni en tu código.

## Requisitos

- **Docker** (la prueba se hace dentro de un contenedor; no toca tu sistema).
- Hardware mínimo: **2 GB de RAM, 2 CPU y 1 GB de disco libre**. La imagen construida desde
  `entorno/Dockerfile` ocupa ~800 MB.
- Alternativa sin Docker: Python 3.12 y `pip install "tools-registry[server]"`.
- No hace falta cuenta, ni tarjeta, ni clave real de ningún servicio.

## Entorno de pruebas

El entorno se construye **con Docker** a partir del fichero `entorno/Dockerfile`:

```bash
docker build -t repro-treg-claves-agentes:local entorno/
docker run --rm -v "$PWD:/trabajo" -w /trabajo repro-treg-claves-agentes:local bash demo.sh
```

Dentro del contenedor hay Python 3.12, `curl`, `jq`, `sqlite3` y el paquete
`tools-registry[server]`. La demo usa el upstream público `https://httpbingo.org`, que
devuelve las cabeceras que recibe: así se ve la inyección sin depender de ninguna API.

## Pasos

```bash
bash demo.sh          # la demo completa, de principio a fin
```

`demo.sh` hace esto, en orden:

1. Arranca el registro (`python3 -m treg upgrade` y luego `python3 -m treg`) y consulta su ruta
   `meta` para leer la versión que ha arrancado.
2. Pide un código de un solo uso (endpoint `auth/email/start`, modo desarrollo) y abre
   sesión con `treg login --token`; crea el equipo con `treg org create`.
3. Guarda la clave una vez: `treg secret add OPENAI_KEY --value …` y la enseña cifrada
   leyendo la base con `sqlite3`.
4. Registra la herramienta con la regla de inyección:
   `treg tool add eco --base-url … --bind 'secret=1,name=X-Key,format=PRE-{secret}-POST'`.
5. Llama sin la clave en el entorno: `treg call eco "/headers"` y muestra la cabecera que
   llega al upstream.
6. Repite la llamada con un token inválido para ver que el registro no atiende.

Para repetir solo la comprobación:

```bash
bash pruebas/pruebas.sh
```

## Qué hace cada fichero

- `demo.sh` — la demo completa, narrada por pantalla. Es el guion del vídeo, ejecutable.
- `entorno/Dockerfile` — construye el entorno de pruebas con Docker: Python 3.12, las
  herramientas que usa la demo (`curl`, `jq`, `sqlite3`) y el paquete `tools-registry[server]`.
- `pruebas/pruebas.sh` — repite la demo y comprueba que aparecen las tres pruebas clave.
- `.env.example` — las variables de entorno que usa la demo, sin ningún secreto real.
- `paquete.json` — los datos del paquete (comando, salida esperada, versión).
- `material.json` — los datos de publicación (slug, título, fecha prevista).
- `README.md` — este documento.

## Resultado esperado

Lo importante aparece en dos líneas:

```
X-Key que llega al upstream: PRE-clave-falsa-123456-POST
gAAAAA...   (la clave guardada en la base, cifrada)
```

Y al final:

```
OK: la clave vive en el registro, no en el código
```

La clave de mentira del vídeo empieza por `sk-` para que se vea como una de verdad; en este
paquete es `clave-falsa-123456` para que ningún escáner la confunda con una credencial real.

## Coste / credenciales

- **Coste: cero.** Todo corre en local; el único tráfico externo es la llamada de prueba a
  `https://httpbingo.org` y la descarga del paquete desde PyPI.
- **No pide credenciales.** La clave maestra que cifra la base se genera en el momento con
  `python3 -m treg keygen` y no se guarda en ningún sitio del paquete.

## Cuándo NO usarlo

- Un solo proyecto y una sola clave: un `.env` bien ignorado por git es más simple.
- Si necesitas enrutar modelos de lenguaje, esto es otra cosa: aquí se registran
  herramientas y credenciales, no se enrutan modelos.
- En producción con varios equipos, revisa antes permisos, rotación de `TREG_SECRET_KEY` y
  respaldo de la base.

## Solución de problemas

- **`base_url must be a public http(s) address…`** — el registro rechaza por diseño
  direcciones locales, privadas y de metadatos de la nube. Es el guardarraíl del que habla el
  vídeo: usa un dominio público, no `127.0.0.1`.
- **`invalid token`** — la sesión del CLI no está abierta: repite `treg login --token`.
- **El puerto 18790 está ocupado** — cambia `PORT` y el `base_url` de `tregcli.json`.
- **La demo falla al arrancar** — mira `servidor.log`: suele ser una base a medio migrar;
  borra `treg.db` y vuelve a lanzar.

## Dónde está el código

`pip install "tools-registry[server]"` — proyecto `superdesigndev/treg` (0.33.0). La demo se
grabó con la versión de servidor, sin el panel web, sobre Python 3.12.
