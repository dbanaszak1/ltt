#!/bin/sh
set -e

MIGRATION_MAX_ATTEMPTS="${MIGRATION_MAX_ATTEMPTS:-10}"
MIGRATION_RETRY_DELAY="${MIGRATION_RETRY_DELAY:-3}"


if [ "${RUN_MIGRATIONS:-1}" = "1" ]; then
  echo "Running migrations..."

  attempt=1
  until alembic upgrade head; do
    if [ "$attempt" -ge "$MIGRATION_MAX_ATTEMPTS" ]; then
      echo "Migrations failed after $attempt attempts, aborting startup" >&2
      exit 1
    fi
    echo "Migration attempt $attempt/$MIGRATION_MAX_ATTEMPTS failed (DB not ready?), retrying in ${MIGRATION_RETRY_DELAY}s..."
    attempt=$((attempt + 1))
    sleep "$MIGRATION_RETRY_DELAY"
  done
fi

echo "Starting app..."
exec "$@"
