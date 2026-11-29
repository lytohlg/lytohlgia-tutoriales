# Entorno de pruebas del vídeo «Leer y editar tu proyecto de DaVinci Resolve sin abrirlo (davinci-resolve-mcp)» — @lytohlgIA
# ---------------------------------------------------------------------------
# Esta es la máquina donde se probó el material. Se construye con:
#     docker build -t repro-davinci-resolve-sin-abrirlo:local entorno
# Reglas: versiones FIJADAS (reproducible) y ningún dato personal dentro de la imagen.
FROM node:20-slim

# Dependencias del sistema: python3, unzip y ffmpeg son lo único que necesita la demo
# (node ya viene en la imagen base). ffmpeg genera el plano de prueba del paso 0:
# el paquete no lleva binarios dentro.
RUN apt-get update && apt-get install -y --no-install-recommends \
      python3 \
      unzip \
      ffmpeg \
      git \
      ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# El servidor MCP que se usa en el vídeo, fijado a un commit concreto.
# Licencia del proyecto: MIT. Repo: https://github.com/samuelgursky/davinci-resolve-mcp
ARG REPO_COMMIT=98e7bcc1695a8e22ec3c35379da8533fb68f4713
RUN git clone https://github.com/samuelgursky/davinci-resolve-mcp /opt/repo \
    && cd /opt/repo \
    && git checkout "${REPO_COMMIT}"

# Dependencias del servidor (sin las opcionales: no hacen falta para la mitad offline).
RUN cd /opt/repo/resolve-advanced \
    && npm install --omit=dev --omit=optional --no-audit --no-fund

WORKDIR /trabajo
