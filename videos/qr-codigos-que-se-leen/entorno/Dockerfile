# Entorno de pruebas del vídeo «Genera los QR de tu wifi y comprueba que se leen con python-qrcode» — @lytohlgIA
# ---------------------------------------------------------------------------
# Esta es la máquina donde se probó el material. Se construye con:
#     docker build -t repro-qr-codigos-que-se-leen:local entorno
# Reglas: versiones FIJADAS (reproducible) y ningún dato personal dentro de la imagen.
FROM python:3.11-slim

# libglib2.0-0: lo necesita opencv-python-headless en Debian slim
RUN apt-get update && apt-get install -y --no-install-recommends \
      libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Dependencias de Python con versión fijada (verificado al construir la imagen)
RUN pip install --no-cache-dir \
      "qrcode[pil]==8.2" \
      "opencv-python-headless==4.10.0.84"

WORKDIR /trabajo
