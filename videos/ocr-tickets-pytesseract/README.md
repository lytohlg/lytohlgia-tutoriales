# pytesseract: convierte las fotos de tus tickets en una tabla de gastos, sin teclear

> Material del vídeo **pytesseract: convierte las fotos de tus tickets en una tabla de gastos, sin teclear**
> del canal [@lytohlgIA](https://www.youtube.com/@lytohlgIA). Aquí está exactamente lo que se ejecuta
> en el vídeo, listo para que lo reproduzcas tú.

## El problema

Tienes los tickets del mes en fotos del móvil. Para pasarlos a la hoja de gastos hay que abrirlos uno
a uno y teclear comercio, fecha e importe. Con veinte tickets son cuarenta minutos y dos erratas; con
trescientos, una tarde.

Un OCR lee texto de imágenes. El detalle que casi nadie cuenta: **funciona bien con un escaneo limpio
y regular con la foto de un ticket en la mano**. Este material existe para medir eso en vez de creérselo.

## Qué vas a conseguir

Tres fotos de ticket entran, sale un `gastos.csv` con tres filas correctas (comercio, fecha y total),
y en el camino se mide —con número— cuánto acierta el OCR antes y después de tocar la imagen.

## Qué es pytesseract y qué no

- **Es** un envoltorio de Python alrededor del motor **Tesseract** (el OCR libre de Google). No lee
  imágenes: llama al programa `tesseract`, que sí las lee, y devuelve su texto.
- **No es** un modelo de IA que «entiende» documentos. No adivina campos, no corrige importes y no
  sabe qué es un total. Eso lo pone tu código encima.
- Por eso hace falta instalar **dos cosas**: el motor (`tesseract-ocr`) y el envoltorio (`pytesseract`).
  Sin el motor, el `pip install` deja una librería que no funciona.
- Repo: https://github.com/madmaze/pytesseract (licencia Apache-2.0) · motor: https://github.com/tesseract-ocr/tesseract

**Cuándo usarlo**: facturas y tickets impresos, texto sobre fondo plano, cuando quieres que la imagen
no salga de tu máquina (es gratis y local). **Cuándo no**: letra manuscrita, fotos torcidas con
perspectiva fuerte, o cuando necesitas precisión de céntimos sin revisar nada (ahí hace falta un
servicio de documentos que devuelva campos, no texto).

## Requisitos

**Software**
- Docker instalado (`docker --version`, versión 20.10 o superior) — si no lo tienes:
  https://docs.docker.com/get-docker/
- Python 3.12 o superior si quieres ejecutarlo sin contenedor (`python3 --version`).

**Hardware** (mínimo para el entorno de pruebas)
- 2 GB de RAM libres, 1 CPU y 1 GB de disco para la imagen del contenedor.

**Tiempo estimado**: 10 minutos la primera vez (incluye descargar la imagen base).

## Entorno de pruebas

Todo lo que sale en el vídeo se probó **en un contenedor limpio**, y aquí tienes ese mismo entorno
para repetirlo tú:

- `entorno/Dockerfile` — la máquina: `python:3.12-slim` + `tesseract-ocr`, `tesseract-ocr-spa` (modelo
  de español) y las tres librerías de Python con la versión fijada.
- `pruebas/pruebas.sh` — construye esa máquina y ejecuta la demo dentro, en limpio.

**Paso 1 — construir la máquina** (una sola vez):
```bash
docker --context default build -t repro-ocr-tickets-pytesseract:local entorno
```

**Paso 2 — ejecutar la demo dentro**, sin privilegios de root y con esta carpeta montada en
**solo lectura** (el script trabaja sobre una copia en `/tmp`):
```bash
docker --context default run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp -v "$PWD:/trabajo:ro" repro-ocr-tickets-pytesseract:local bash -lc "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
```

**Paso 3 — o las dos cosas de una vez**, que es lo que usamos nosotros:
```bash
bash pruebas/pruebas.sh
```

## Pasos

1. Copia esta carpeta a tu máquina y entra en ella: `cd ocr-tickets-pytesseract`
2. `bash demo.sh` (dentro del contenedor del paso 2, o en tu máquina si tienes tesseract instalado).

No hay claves: este material no pide credenciales.

## Qué hace cada script

| Fichero | Para qué sirve |
|---|---|
| `scripts/generar_tickets.py` | Genera tres tickets y los estropea a propósito (giro, sombra, ruido, JPEG). También escribe la **verdad de referencia** (`verdad/t01.txt`), sin la cual no se puede medir nada. |
| `scripts/medir.py` | Cuenta palabras exactas acertadas contra la verdad de referencia. Una palabra mal escrita no cuenta. |
| `scripts/ocr_crudo.py` | Lee las fotos tal cual: una línea de `pytesseract.image_to_string`. Es el punto de partida honesto. |
| `scripts/pasos.py` | Mide el acierto de cada paso del preprocesado (luz plana, mediana, x2, enfoque, binarizado) con dos modos de página. El que elige la receta es este script, no el gusto. |
| `scripts/preprocesar.py` | La receta ganadora: aplanar la luz (dividir por el propio fondo desenfocado) y `--psm 6`. |
| `scripts/confianza.py` | `image_to_data`: cuánto se fía el motor de cada palabra. Sirve para saber qué mirar a mano. |
| `scripts/lectura.py` | Las reglas de lectura (comercio, fecha, total) como funciones, para poder probarlas por separado. |
| `scripts/extraer.py` | Del texto a las tres columnas. Recorre `procesadas/`, escribe `gastos.csv` y marca `REVISAR` lo que no ha podido leer. |
| `scripts/limite_regex.py` | El límite del patrón de importes: con miles, `1.234,56` se lee `4,56`. Medido, no supuesto. |
| `demo.sh` | Las órdenes del vídeo, en el mismo orden. |
| `entorno/Dockerfile` | La máquina de pruebas, con versiones fijadas. |
| `pruebas/pruebas.sh` | Construye el entorno y ejecuta la demo en limpio. La prueba previa a publicar. |

## Resultado esperado

Medido en el contenedor, tres tickets (salida real, no la que nos gustaría):

```
MEDIA SIN PREPROCESAR: 12.7%      # 0.0% / 38.1% / 0.0%
MEDIA: 98.4% de palabras correctas # 100.0% / 95.2% / 100.0%
```

y al final, la tabla:

```
COMERCIO                FECHA           TOTAL
FERRETERIA LOPEZ        04/03/2026      45.55
SUPERMERCADO ALBA       11/03/2026       6.33
TALLER RUIZ             19/03/2026      83.50
                                       135.38 EUR   (3 tickets)
```

Dos avisos que el vídeo dice en voz alta y aquí quedan escritos:

- **Binarizar empeora** en estas fotos: 88,1% frente a 98,4% solo aplanando la luz. Es el consejo más
  repetido de los tutoriales de OCR y aquí resta. Por eso `pasos.py` mide en lugar de opinar.
- **98,4% de palabras correctas no es una fila correcta**: el porcentaje cuenta palabras de toda la
  página; si la que falla es el importe, la fila está mal. Y el patrón de importes asume hasta tres
  cifras enteras: `TOTAL 1.234,56` se lee `4,56` (lo mide `scripts/limite_regex.py`). Por eso el CSV
  escribe `REVISAR` cuando un campo no aparece, en vez de rellenarlo.

## Coste y credenciales

Nada: todo es local y gratis. No hay claves, no hay API y nada sale de tu máquina.

El fichero `.env.example` existe como plantilla estándar de los paquetes del canal y está vacío a
propósito: aquí no hay ninguna credencial que rellenar. No copies nada a `.env`.

## Solución de problemas

- **`tesseract is not installed or it's not in your PATH`**: falta el motor. En Debian/Ubuntu:
  `sudo apt install tesseract-ocr tesseract-ocr-spa`.
- **Todo en inglés raro** (`factura` → `factura` pero `ñ` mal): falta el modelo de español
  (`tesseract-ocr-spa`) o no pusiste `lang="spa"`.
- **El importe sale vacío o mal**: mira `procesadas/*.png`. Si el número no se ve nítido ahí, ningún
  truco de configuración lo va a arreglar: hace falta mejor foto o más resolución.
- **Error de permisos al ejecutar**: usa la orden del paso 2 con `--user 1000:1000` y `HOME=/tmp`.

## Licencia

MIT — puedes usar, modificar y distribuir este código libremente. Ver `LICENSE` en la raíz del repositorio.
