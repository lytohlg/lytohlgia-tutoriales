# Entorno de pruebas del vídeo «Tu script no avisa cuando escribes mal una opción: Typer lo rechaza por ti» — @lytohlgIA
# ---------------------------------------------------------------------------
# Esta es la máquina donde se probó el material. Se construye con:
#     docker build -t repro-cli-de-gastos-sin-categorias-fantasma:local entorno
# Reglas: versiones FIJADAS (reproducible) y ningún dato personal dentro de la imagen.
FROM python:3.12-slim

# Son las versiones exactas del vídeo: fijarlas evita que la demo cambie
# de comportamiento sola (Typer cambia mensajes entre versiones menores).
RUN pip install --no-cache-dir "typer==0.29.3" "pytest==9.2.0"

WORKDIR /trabajo
