#!/usr/bin/env bash
# La version "de toda la vida": un bucle con el cliente ssh del sistema.
# Funciona, pero devuelve texto que hay que interpretar a mano y va de uno en uno.
cd /opt/demo
for p in 2221 2222 2223 2224 2225; do
  printf "puerto %s: " "$p"
  ssh -o BatchMode=yes -o StrictHostKeyChecking=no -o ConnectTimeout=2 \
      -i claves/id_ed25519 -p "$p" ops@127.0.0.1 "printf 'carga '; uptime | sed 's/.*average: //; s/,.*//'" 2>&1 | tail -1
done
