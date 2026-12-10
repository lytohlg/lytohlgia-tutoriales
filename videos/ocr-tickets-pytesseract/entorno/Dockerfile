# Entorno de pruebas del vídeo «pytesseract: convierte las fotos de tus tickets
# en una tabla de gastos, sin teclear» — @lytohlgIA
# ---------------------------------------------------------------------------
# Esta es la máquina donde se probó el material. Se construye con:
#     docker build -t repro-ocr-tickets-pytesseract:local entorno
# Reglas: versiones FIJADAS (reproducible) y ningún dato personal dentro de la imagen.
FROM python:3.12-slim

# Tesseract es el motor de OCR de verdad; pytesseract solo lo llama desde Python.
# El paquete -spa añade el modelo de español (sin él, "factura" se lee mal).
# fonts-dejavu-core solo hace falta para GENERAR las fotos de prueba.
RUN apt-get update && apt-get install -y --no-install-recommends \
      tesseract-ocr \
      tesseract-ocr-spa \
      fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

# Dependencias de Python, con la versión fijada:
RUN pip install --no-cache-dir pytesseract==0.3.13 Pillow==11.0.0 numpy==2.2.1

WORKDIR /trabajo
