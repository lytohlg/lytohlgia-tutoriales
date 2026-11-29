FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
        curl jq sqlite3 ca-certificates procps \
    && rm -rf /var/lib/apt/lists/*
RUN pip install --no-cache-dir "tools-registry[server]==0.33.0"
WORKDIR /trabajo
