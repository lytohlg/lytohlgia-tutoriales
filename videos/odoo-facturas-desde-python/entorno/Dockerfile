# Entorno de pruebas del vídeo «Cómo automatizar tus facturas con Odoo y Python» — @lytohlgIA
# ---------------------------------------------------------------------------
# Esta es la máquina donde se probó el material. Se construye con:
#     docker build -t repro-odoo-facturas-desde-python:local entorno
# Reglas: versiones FIJADAS (reproducible) y ningún dato personal dentro de la imagen.
#
# La imagen oficial de Odoo trae el ERP, pero NO trae la base de datos: se instala
# PostgreSQL en la misma máquina para que la demo sea un único contenedor.
FROM odoo:19.0

USER root

# El repositorio PGDG que trae la imagen no publica aquí el paquete de servidor
# (sólo clientes) y sus paquetes -common chocan con los de Ubuntu: se retira y se
# usa PostgreSQL 16 de Ubuntu (el que corresponde a esta versión).
RUN for f in /etc/apt/sources.list.d/*pgdg*; do [ -e "$f" ] && mv "$f" "$f.disabled"; done; \
    apt-get update \
 && apt-get install -y --allow-downgrades --no-install-recommends \
        postgresql-common=257build1.1 \
        postgresql-client-common=257build1.1 \
        postgresql-16 postgresql-client-16 \
 && rm -rf /var/lib/apt/lists/*

# PostgreSQL de Debian deja los binarios fuera del PATH de la imagen: los scripts
# del paquete resuelven la ruta con  ls -d /usr/lib/postgresql/*/bin .

WORKDIR /trabajo

# La demo necesita escribir en su propio directorio de trabajo (libro de odoo, CSV de salida).
USER odoo
