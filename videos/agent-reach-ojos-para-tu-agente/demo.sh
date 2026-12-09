#!/usr/bin/env bash
# Demo del vídeo «Dale ojos a tu agente de IA con Agent Reach: GitHub, YouTube y webs sin APIs» — @lytohlgIA
# Reglas: rutas RELATIVAS, valores en variables de entorno, nada hardcodeado.
set -uo pipefail

echo "== Dale ojos a tu agente de IA con Agent Reach: GitHub, YouTube y webs sin APIs =="
echo

echo "--- 1) Un repositorio de GitHub, como texto estructurado ---"
agent-reach read "https://github.com/Panniantong/Agent-Reach" | python3 -m json.tool | head -12
echo

echo "--- 2) Buscar repositorios ---"
agent-reach github search "sqlite in python" --limit 3 | python3 -m json.tool | head -14
echo

echo "--- 3) Leer un repositorio concreto (README como texto) ---"
agent-reach github read simonw/sqlite-utils | python3 -m json.tool | head -10
echo

echo "--- 4) Un vídeo de YouTube: metadatos y descripción (NO es la transcripción) ---"
agent-reach youtube read "https://www.youtube.com/watch?v=Kp4Mvapo5kc" | python3 -m json.tool | head -12
echo

echo "--- 5) Buscar vídeos ---"
agent-reach youtube search "python para principiantes" --limit 2 | python3 -m json.tool | head -14
echo

echo "--- 6) Cualquier web ---"
agent-reach read "https://www.python.org/" | python3 -m json.tool | head -8
echo

echo "--- 7) Qué canales están listos y cuáles piden algo más ---"
agent-reach doctor --text | head -8
echo

echo "--- 8) Un límite real: X/Twitter sin sesión (error, no magia) ---"
agent-reach twitter search "python" --limit 3 | head -6 || true
echo

echo "--- 9) Integración en 15 líneas: la CLI como contexto para tu agente ---"
python3 scripts/agente.py entrada/urls.txt
echo
echo "✔ Fin de la demo."
