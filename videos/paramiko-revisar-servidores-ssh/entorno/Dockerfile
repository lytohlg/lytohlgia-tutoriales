# Entorno de pruebas del vídeo «paramiko: revisa tus servidores por SSH en paralelo» — @lytohlgIA
# ---------------------------------------------------------------------------
# Es la misma máquina que se usó para grabar: Python 3.13 + paramiko 3.5.1 + servidor
# OpenSSH (para levantar los cinco servidores de laboratorio dentro del propio contenedor).
# Se construye con:
#     docker build -t repro-paramiko-servidores:local entorno
# Reglas: versiones FIJADAS y ningún dato personal dentro de la imagen.
FROM python:3.13-slim

RUN apt-get update \
 && apt-get install -y --no-install-recommends openssh-server openssh-client iproute2 \
 && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir paramiko==3.5.1

# Usuario sin privilegios con uid 1000: sshd puede arrancar como ese usuario y autenticar
# al mismo usuario sin necesitar root (el servidor de laboratorio corre en 127.0.0.1).
RUN useradd -m -u 1000 -s /bin/bash ops \
 && mkdir -p /opt/demo \
 && chown -R 1000:1000 /opt/demo

ENV PYTHONUNBUFFERED=1
WORKDIR /opt/demo
CMD ["bash"]
