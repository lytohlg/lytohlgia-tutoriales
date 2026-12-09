# Entorno de pruebas del vídeo «Dale ojos a tu agente de IA con Agent Reach: GitHub, YouTube y webs sin APIs» — @lytohlgIA
# ---------------------------------------------------------------------------
# Esta es la máquina donde se probó el material. Se construye con:
#     docker build -t repro-agent-reach-ojos-para-tu-agente:local entorno
# Reglas: versiones FIJADAS (reproducible) y ningún dato personal dentro de la imagen.
FROM python:3.12-slim

# ca-certificates: necesario para que pip descargue por HTTPS.
RUN apt-get update && apt-get install -y --no-install-recommends \
      ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Agent Reach se distribuye como ZIP en cada release de GitHub.
# (OJO: en PyPI existe un «agent-reach» 0.1.0 que NO es este proyecto.)
RUN pip install --no-cache-dir \
      "https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip"

WORKDIR /trabajo
