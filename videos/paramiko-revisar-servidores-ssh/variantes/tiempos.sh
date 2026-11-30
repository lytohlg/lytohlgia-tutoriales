#!/bin/bash
# tiempos.sh -- mide el mismo trabajo en serie y en paralelo.
# El tiempo del shell sale por stderr: aqui se captura y se pasa a stdout.
cd /opt/demo || exit 2

serie=$( { TIMEFORMAT='%R'; time bash revisa_viejo.sh > /dev/null; } 2>&1 )
echo "en serie ${serie} s"

paralelo=$( { TIMEFORMAT='%R'; time python3 salud.py > /dev/null; } 2>&1 )
echo "en paralelo ${paralelo} s"
