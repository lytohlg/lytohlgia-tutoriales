#!/usr/bin/env bash
# revisa_cron.sh -- lo que se pone en el cron: el codigo de salida decide.
cd /opt/demo || exit 2

if python3 salud.py > /tmp/salud.txt; then
  echo "todo bien: $(grep responde /tmp/salud.txt)"
else
  echo "ALERTA: $(grep responde /tmp/salud.txt)"
  echo "codigo de salida 1: esto el cron lo convierte en un aviso"
  exit 1
fi
