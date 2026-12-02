FROM python:3.14-alpine

LABEL org.opencontainers.image.title="my-docker-lab: swarm" \
      org.opencontainers.image.description="Flask + Redis counter showing the replica that served the request" \
      org.opencontainers.image.source="https://github.com/linh-ktran/my-docker-lab"

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080

WORKDIR /app

# Dependencies before code, so this layer stays cached when only the code changes.
# pip is removed afterwards: not needed at runtime, and it vendors libraries with CVEs.
COPY requirements.txt .
RUN apk upgrade --no-cache \
    && pip install --no-cache-dir -r requirements.txt \
    && pip uninstall -y pip \
    && adduser -D -u 10001 app

COPY app/ .

USER 10001
EXPOSE 8080

# Swarm uses this to decide when a replica is ready during rolling updates
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
  CMD ["sh", "-c", "wget -qO- http://127.0.0.1:${PORT}/healthz || exit 1"]

# Gunicorn binds to 0.0.0.0:$PORT when PORT is set
CMD ["gunicorn", "--access-logfile", "-", "app:app"]
