#!/usr/bin/env bash
set -euo pipefail

echo "Waiting for PostgreSQL at ${POSTGRES_HOST:-db}:${POSTGRES_PORT:-5432}..."
until python - <<'PYCODE'
import os, socket, time
host = os.getenv("POSTGRES_HOST", "db")
port = int(os.getenv("POSTGRES_PORT", "5432"))
s = socket.socket()
try:
    s.settimeout(1)
    s.connect((host, port))
    s.close()
except OSError:
    raise SystemExit(1)
PYCODE
do
  echo "Postgres is unavailable - sleeping"
  sleep 1
done

echo "Postgres is up - running migrations"
python manage.py migrate --noinput

echo "Starting Django server"
python manage.py runserver 0.0.0.0:8000


