# Entorno de pruebas del vídeo «Tu CSV de 12.000 filas, consultado con SQL: sqlite-utils» — @lytohlgIA
# ---------------------------------------------------------------------------
# Esta es la máquina donde se probó el material. Se construye así:
#     docker build -t repro-sqlite-utils-csv:local entorno
# Reglas: versiones FIJADAS (reproducible) y ningún dato personal dentro de la imagen.
# No copia nada del paquete: el material se monta en tiempo de ejecución.
FROM python:3.12-slim

# La única dependencia, con versión fijada: la misma que sale en el vídeo (4.2.2).
RUN pip install --no-cache-dir "sqlite-utils==4.2.2"

WORKDIR /trabajo
CMD ["bash"]
