# Entorno de pruebas del vídeo «Deja de escribir SQL a mano con SQLAlchemy» — @lytohlgIA
# ---------------------------------------------------------------------------
# Esta es la máquina donde se probó el material. Se construye con:
#     docker build -t repro-sqlalchemy-orm-python:local entorno
# Reglas: versiones FIJADAS (reproducible) y ningún dato personal dentro de la imagen.
FROM python:3.12-slim

# Dependencias del sistema (descomenta si hacen falta, una por línea):
# RUN apt-get update && apt-get install -y --no-install-recommends \
#       <paquete> \
#     && rm -rf /var/lib/apt/lists/*

# Dependencias de Python, SIEMPRE con la versión fijada:
# (SQLAlchemy viene en un wheel: no hace falta ningún compilador ni paquete del sistema)
RUN pip install --no-cache-dir sqlalchemy==2.0.44

WORKDIR /trabajo
