#!/usr/bin/env bash
# Demo del vídeo «Una clave de API para todos mis agentes, y ninguno la ve (treg)» — @lytohlgIA
# Reglas: rutas RELATIVAS, sin credenciales reales, la clave que se guarda es de mentira.
# El upstream es público (httpbingo.org): el registro rechaza direcciones privadas.
set -euo pipefail

cd "$(dirname "$0")"

export TREG_EMAIL_DEV_MODE=true          # sin SMTP: el código de un solo uso se imprime
export TREG_DATABASE_URL="sqlite+aiosqlite:///./treg.db"
export TREG_CONFIG="$PWD/tregcli.json"   # el CLI guarda su sesión aquí, no en el HOME
export TREG_SECRET_KEY="$(python3 -m treg keygen)"   # clave maestra Fernet de esta ejecución
export PORT=18790

echo '{"base_url":"http://127.0.0.1:18790"}' > "$TREG_CONFIG"

echo "== 1. El registro arranca y crea su base =="
python3 -m treg upgrade
python3 -m treg > servidor.log 2>&1 &
SRV=$!
trap 'kill $SRV 2>/dev/null || true' EXIT
curl -s --retry 40 --retry-delay 1 --retry-connrefused -o /dev/null http://127.0.0.1:18790/meta
curl -s http://127.0.0.1:18790/meta | python3 -c 'import json,sys; d=json.load(sys.stdin); print("version:", d.get("treg_version"))'

echo
echo "== 2. Sesión sin contraseña: código de un solo uso (modo desarrollo) =="
CODE=$(curl -s -X POST http://127.0.0.1:18790/auth/email/start \
  -H 'content-type: application/json' -d '{"email":"demo@example.com"}' | python3 -c 'import json,sys; print(json.load(sys.stdin)["dev_code"])')
TOK=$(curl -s -X POST http://127.0.0.1:18790/auth/email/verify \
  -H 'content-type: application/json' -H 'X-Treg-Key-Protocol: 1' \
  -d "{\"email\":\"demo@example.com\",\"code\":\"$CODE\"}" | python3 -c 'import json,sys; print(json.load(sys.stdin)["token"])')
treg login --token "$TOK"
treg org create "mi equipo"

echo
echo "== 4. La clave se guarda UNA vez y en la base queda cifrada =="
treg secret add OPENAI_KEY --value clave-falsa-123456
treg secret ls
sqlite3 treg.db "select name, substr(value,1,24) from secret;"

echo
echo "== 4. La herramienta se registra con la regla de inyección =="
treg tool add eco --base-url https://httpbingo.org \
  --bind 'secret=1,name=X-Key,format=PRE-{secret}-POST'
treg tool ls

echo
echo "== 5. Llamada SIN la clave en mi entorno: la inyecta el proxy =="
echo "claves en mi entorno: $(env | grep -c clave-falsa || true)"
treg call eco /headers | python3 -c 'import json,sys; print("X-Key que llega al upstream:", json.load(sys.stdin)["headers"]["X-Key"])'

echo
echo "== 6. Con un token inválido el registro no atiende =="
TREG_TOKEN=basura treg call eco /headers 2>&1 | tail -2 || true

echo
echo "OK: la clave vive en el registro, no en el código"
