#!/usr/bin/env bash
# arranca_servidores.sh -- levanta los cinco servidores SSH de laboratorio del vídeo.
# Todo en 127.0.0.1: los puertos 2221, 2222, 2223 y 2225 escuchan; el 2224 se queda
# cerrado a propósito (es el servidor «caído»). El puerto 2226 acepta la conexión y no
# dice nada (para probar el timeout).
# No usa root: sshd arranca como el mismo usuario que se va a autenticar.
set -u

base=/opt/demo
claves="$base/claves"
mkdir -p "$claves"
chmod 700 "$claves"

# Claves del laboratorio: se generan aquí, nunca se publican.
if [ ! -f "$claves/id_ed25519" ]; then
  ssh-keygen -q -t ed25519 -N "" -f "$claves/id_ed25519"
fi
if [ ! -f "$claves/id_intrusa" ]; then
  ssh-keygen -q -t ed25519 -N "" -f "$claves/id_intrusa"
fi
if [ ! -f "$claves/id_con_frase" ]; then
  ssh-keygen -q -t ed25519 -N "lab2026" -f "$claves/id_con_frase"
fi
chmod 600 "$claves"/id_ed25519 "$claves"/id_intrusa "$claves"/id_con_frase

# Un fichero de claves autorizadas por puerto.
for p in 2221 2222 2223; do
  : > "$claves/authorized_$p"
  cat "$claves/id_ed25519.pub" >> "$claves/authorized_$p"
  chmod 600 "$claves/authorized_$p"
done
# El 2225 tiene autorizada OTRA clave: la buena no entra (clave no autorizada).
cp "$claves/id_intrusa.pub" "$claves/authorized_2225"
chmod 600 "$claves/authorized_2225"
# El 2222 acepta además la clave con frase de paso.
cat "$claves/id_con_frase.pub" >> "$claves/authorized_2222"

# Un host key por puerto y un sshd por puerto, todos como el usuario actual.
for p in 2221 2222 2223 2225; do
  if [ ! -f "$claves/host_$p" ]; then
    ssh-keygen -q -t ed25519 -N "" -f "$claves/host_$p"
  fi
  /usr/sbin/sshd -p "$p" -h "$claves/host_$p" \
    -o ListenAddress=127.0.0.1 \
    -o StrictModes=no \
    -o AuthorizedKeysFile="$claves/authorized_$p" \
    -o PasswordAuthentication=no \
    -o PidFile="$claves/pid_$p"
done

# Puerto 2226: acepta y se queda mudo (no hay banner SSH).
python3 "$base/variantes/muda.py" > /dev/null 2>&1 &
echo "servidores listos: 2221 2222 2223 arriba · 2224 caído · 2225 clave no autorizada · 2226 mudo"
