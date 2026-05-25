#!/usr/bin/env bash

set -euo pipefail

info() {
    printf '[INFO] %s\n' "$1"
}

warn() {
    printf '[WARN] %s\n' "$1"
}

fail() {
    printf '[ERROR] %s\n' "$1" >&2
    exit 1
}

command -v docker >/dev/null 2>&1 || fail "Docker is not installed."
docker compose version >/dev/null 2>&1 || fail "Docker Compose is not installed."

if [ ! -f .env ]; then
    warn ".env not found. Creating it from .env.example."
    cp .env.example .env
    warn "Review .env before using this for a real production deployment."
fi

info "Building and starting services..."
docker compose up -d --build

info "Waiting for the Django service..."
docker compose exec -T web python manage.py check

if grep -q '^DJANGO_SUPERUSER_USERNAME=' .env; then
    info "Creating the configured Django superuser if possible..."
    docker compose exec -T web python manage.py createsuperuser --noinput || true
else
    warn "No DJANGO_SUPERUSER_* values found in .env; skipping automatic superuser creation."
    warn "Create one later with: docker compose exec web python manage.py createsuperuser"
fi

info "Deployment complete."
info "Application: http://localhost"
info "Admin:       http://localhost/admin"
info "Logs:        docker compose logs -f web"
