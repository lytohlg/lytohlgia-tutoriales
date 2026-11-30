# paramiko: revisar cinco servidores por SSH y saber cuál falló

## Qué problema resuelve

Con dos servidores ya empieza: para saber si están vivos abres una terminal por máquina y miras. Con
cinco, se hace a mano una vez y no se vuelve a hacer. Y el fallo no se descubre cuando revisas: se
descubre tres días después, cuando alguien necesita algo de esa máquina.

Este paquete hace lo que hace el vídeo: **un script que revisa todos los servidores a la vez, dice cuál
falló y por qué, y devuelve código de salida 1** para que el cron lo convierta en aviso.

## Qué vas a conseguir

- Cinco servidores SSH de laboratorio levantados en `127.0.0.1` (cuatro arriba, uno caído, uno con la
  clave equivocada, uno mudo) para poder provocar cada fallo sin tocar nada real.
- Una tabla como esta, en menos de una décima por servidor:

  ```
  srv-1  OK      0.14s  carga 6.69
  srv-2  OK      0.15s  carga 6.69
  srv-3  OK      0.15s  carga 6.69
  srv-4  FALLO   0.00s  nadie escucha en ese puerto
  srv-5  FALLO   0.13s  la clave no esta autorizada

  3/5 responden  -  2 con problema  -  0.16s en total
  ```
- Ejecutar una orden en remoto separando salida y error, subir un fichero por SFTP comprobando el
  hash, y el script que se pone en el cron.

## Requisitos

- Docker, para el camino corto (el entorno de pruebas de abajo).
- Si lo quieres sin Docker: cualquier Linux con `python3`, `paramiko` y `openssh-server` (para los
  servidores de laboratorio). También sirve macOS; los puertos y rutas son los del vídeo.
- No hace falta ninguna cuenta ni clave de nadie: las claves del laboratorio **se generan en tu
  máquina** la primera vez que ejecutas `arranca_servidores.sh`.

## Entorno de pruebas

Se construye con **`entorno/Dockerfile`** (Python 3.13.18 + `paramiko==3.5.1` + OpenSSH). Es la misma
máquina con la que se grabó el vídeo: versiones fijadas, nada que cambie solo.

Hardware mínimo real: **1 núcleo de CPU y 512 MB de RAM**; el contenedor ocupa unos **250 MB de disco**
(imagen base incluida). No necesita GPU ni más memoria, y no abre nada hacia fuera: todo escucha en
`127.0.0.1`.

```bash
docker build -t repro-paramiko-revisar-servidores-ssh:local entorno
docker run --rm --user 1000:1000 --workdir /tmp -e HOME=/tmp \
  -v "$PWD:/trabajo:ro" repro-paramiko-revisar-servidores-ssh:local \
  bash -lc "set -e; mkdir -p /tmp/repro && cp -r /trabajo/. /tmp/repro/ && cd /tmp/repro && bash demo.sh"
```

La prueba completa es **`pruebas/pruebas.sh`**: construye la imagen, ejecuta la demo en un contenedor
limpio, sin privilegios y con la carpeta en solo lectura, y comprueba que la salida dice lo mismo que
el vídeo. Si termina con «TODO OK», tu copia funciona.

## Pasos

1. `bash demo.sh` — hace todo en orden: versión de paramiko, claves, servidores, tabla, orden remota,
   SFTP, cron y la comparación serie/paralelo.
2. Mira la séptima sección: el bucle de shell (en serie, el «antes») contra el script (en paralelo). En
   la máquina del vídeo el primero tardó **0.844 s** y el segundo **0.367 s**. Tu cifra cambiará con la
   carga y con la latencia: lo que no cambia es que la serie crece con el número de servidores y la
   paralela se queda donde está el más lento.
3. Para usarlo con tus servidores: cambia la lista `SERVIDORES` de `salud.py` y la constante `CLAVE`
   por tu clave. Nada más. El código de salida (`1` si alguno falla) ya está listo para el cron.
4. En el cron, mete `revisa_cron.sh` (o el `python3 salud.py` a pelo) y haz que el aviso salte con el
   código de salida. Un cron que solo guarda la salida en un fichero no avisa a nadie.

## Qué hace cada fichero

| Fichero | Qué es |
|---|---|
| `demo.sh` | El recorrido completo del vídeo, en orden. Es lo que se ejecuta. |
| `arranca_servidores.sh` | Genera las claves del laboratorio y levanta cuatro `sshd` en 127.0.0.1 (2221, 2222, 2223, 2225). El 2224 se queda caído a propósito. |
| `salud.py` | **El script del vídeo**: revisa los cinco servidores en paralelo, resume cada fallo y devuelve código 1 si alguno no responde. |
| `exec_remoto.py` | Ejecuta una orden en un servidor y separa la salida de la terminal del error. |
| `sube_inventario.py` | Sube `inventario.csv` por SFTP y comprueba el hash del fichero que llegó. |
| `revisa_cron.sh` | El envoltorio del cron: convierte el código de salida en un mensaje de alerta. |
| `inventario.csv` | El fichero de ejemplo que se sube por SFTP. |
| `entorno/Dockerfile` | El entorno reproducible (Python y paramiko fijados). |
| `pruebas/pruebas.sh` | La prueba real: construye, ejecuta en limpio y comprueba la salida. |
| `.env.example` | No hay secretos que rellenar: existe porque los scripts consultan `PATH`/`HOME` y el revisor exige declararlas. |
| `paquete.json` / `material.json` | Metadatos del paquete (comando, salida esperada, vídeo). |
| `variantes/tiempos.sh` | Mide el mismo trabajo en serie y en paralelo. |
| `revisa_viejo.sh` | El «antes»: un bucle con `ssh` a pelo, uno detrás de otro (lo usa `variantes/tiempos.sh`). |
| `variantes/lista_remota.py` | Lista un directorio remoto por SFTP. |
| `variantes/disco.py` | Lee el espacio libre y la carga del servidor. |
| `variantes/reintenta.py` | Reintentos con espera contra el servidor caído. |
| `variantes/clave_con_frase.py` | Cómo se pasa una clave **con frase de paso** (sin dejarla en texto plano). |
| `variantes/salida_larga.py` | Salida larga leída por canales, sin cortarse. |
| `variantes/sin_banner.py` | El caso del puerto abierto que no saluda: se queda en timeout. |
| `variantes/muda.py` | Levanta ese puerto mudo (2226) para probar `sin_banner.py`. |

## Resultado esperado

Al final de `demo.sh` tienes que ver:

```
3/5 responden  -  2 con problema  -  0.17s en total
```

y después:

```
codigo de salida: 1
codigo de salida 1: esto el cron lo convierte en un aviso
```

Los tiempos cambian con la máquina: lo que no cambia es que **el 2224 dice «nadie escucha»**, el
**2225 dice «clave no autorizada»** y el código de salida es **1**.

## Coste / credenciales

- **Coste**: cero. Todo corre en tu máquina, en local.
- **Credenciales**: ninguna que valga algo. Las claves del laboratorio se generan al vuelo y solo
  sirven para `127.0.0.1`. No hay ninguna clave privada en el paquete.
- Ojo con lo que copies a producción: `salud.py` usa `AutoAddPolicy`, que acepta la clave del servidor
  la primera vez sin verificarla. Para tus servidores de verdad, cámbialo por una comprobación
  explícita de la huella (`RejectPolicy` + `load_system_host_keys`), que es lo que se explica en el
  vídeo.

## Solución de problemas

- **`Address already in use` al arrancar los servidores**: ya tienes algo en los puertos 2221-2226.
  Mata los `sshd` del laboratorio (`pkill -f "sshd -p 222"`) y vuelve a ejecutar.
- **`clave no autorizada` en TODOS los servidores**: estás ejecutando con otro usuario (las claves
  están en `claves/` y el servidor autoriza al usuario que las generó). Borra `claves/` y ejecuta otra
  vez `arranca_servidores.sh`.
- **`sshd: no hostkeys available`**: falta `openssh-server` o no se puede escribir en `claves/`.
- **Todo dice «nadie escucha»**: los servidores no llegaron a arrancar; mira la salida de
  `arranca_servidores.sh` antes que la de `salud.py`.
- **`Permission denied (publickey)` en el 2226**: ese puerto es el mudo a propósito: no hay servidor
  SSH detrás. El timeout es el resultado esperado.

## De dónde sale

Herramienta: [`paramiko/paramiko`](https://github.com/paramiko/paramiko) — la librería SSH de Python,
licencia **LGPL-2.1**. Es la base sobre la que está construida Fabric (`paramiko>=2.4`), así que lo que
aprendas aquí vale para casi cualquier automatización SSH en Python.

Vídeo: el del canal **@lytohlgIA** de la misma fecha que este paquete. Todo lo que dice la narración se
puede comprobar con lo que imprime `demo.sh`.
