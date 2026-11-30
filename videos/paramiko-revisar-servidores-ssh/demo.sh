#!/usr/bin/env bash
# demo.sh -- reproduce en orden lo que se ve en el vídeo.
#   1. versión de Python y de paramiko
#   2. claves y cinco servidores de laboratorio en 127.0.0.1
#   3. salud.py: los cinco en paralelo, con el motivo de cada fallo y código de salida
#   4. exec_remoto.py: una orden en un servidor, stdout y stderr separados
#   5. sube_inventario.py: un fichero por SFTP y comprobación del hash
#   6. revisa_cron.sh: lo que se pone en el cron (el código de salida decide)
#   7. tiempos.sh: el mismo trabajo en serie y en paralelo
set -u

destino=/opt/demo
mkdir -p "$destino"
if [ "$(pwd)" != "$destino" ]; then
  cp -R . "$destino"/ 2>/dev/null
fi
cd "$destino" || exit 2
chmod +x arranca_servidores.sh revisa_cron.sh variantes/tiempos.sh 2>/dev/null

echo "== 1. Python y paramiko =="
python3 -c "import sys, paramiko; print('python', sys.version.split()[0], '· paramiko', paramiko.__version__)"
echo
echo "== 2. Claves y servidores de laboratorio =="
bash arranca_servidores.sh
sleep 1
echo
echo "== 3. salud.py (cinco servidores en paralelo) =="
python3 salud.py
echo "codigo de salida: $?"
echo
echo "== 4. exec_remoto.py =="
python3 exec_remoto.py
echo
echo "== 5. sube_inventario.py (SFTP + hash) =="
python3 sube_inventario.py
echo
echo "== 6. revisa_cron.sh =="
bash revisa_cron.sh
echo "codigo de salida: $?"
echo
echo "== 7. tiempos.sh (serie contra paralelo) =="
bash variantes/tiempos.sh
