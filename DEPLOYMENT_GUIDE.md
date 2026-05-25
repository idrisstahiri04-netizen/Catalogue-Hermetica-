# Hermetica Store Deployment Guide

Complete guide for deploying the Hermetica Store Django bookshop.

## Prerequisites

### System Requirements
- **CPU**: 2+ cores
- **RAM**: 2GB minimum (4GB recommended)
- **Disk**: 10GB free space
- **OS**: Ubuntu 20.04+, macOS 10.15+, or Windows 10+ with WSL2

### Software Requirements
- Docker 20.10+
- Docker Compose 2.0+
- Git
- curl

## Installation

### 1. Install Docker

#### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install -y curl
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
newgrp docker
```

#### macOS
```bash
brew install docker docker-compose
# or download Docker Desktop from https://www.docker.com/products/docker-desktop
```

#### Windows
Download and install Docker Desktop from: https://www.docker.com/products/docker-desktop

Ensure WSL2 is enabled for optimal performance.

### 2. Verify Installation
```bash
docker --version
docker-compose --version
```

## Deployment Steps

### Option 1: Automated Deployment

```bash
cd /path/to/ecommerce_projet
chmod +x deploy.sh
./deploy.sh
```

### Option 2: Manual Deployment

#### Step 1: Clone Repository
```bash
git clone https://github.com/hamzaahrim0/Tp-Django-.git
cd Tp-Django-
```

#### Step 2: Configure Environment
```bash
cp .env.example .env
# Edit .env with your settings
nano .env
```

Key environment variables:
```env
DEBUG=False
SECRET_KEY=your-very-secret-key-change-in-production
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DB_NAME=ecommerce_db
DB_USER=postgres
DB_PASSWORD=strong_password_here
```

#### Step 3: Build Docker Images
```bash
docker-compose build
```

#### Step 4: Start Services
```bash
docker-compose up -d
```

#### Step 5: Run Migrations
```bash
docker-compose exec web python manage.py migrate
```

#### Step 6: Create Superuser
```bash
docker-compose exec web python manage.py createsuperuser
```

#### Step 7: Collect Static Files
```bash
docker-compose exec web python manage.py collectstatic --noinput
```

## Accessing Your Application

- **Web**: `http://localhost` or `http://yourdomain.com`
- **Admin**: `http://localhost/admin` or `http://yourdomain.com/admin`
- **API**: `http://localhost/api`

## Docker Compose Services

### Web Service (Django)
- Port: 8000 (internal)
- Exposes through Nginx on port 80
- Auto-restarts on failure
- Health checks every 10 seconds

### Database Service (PostgreSQL)
- Port: 5432
- Persistent volume: `postgres_data`
- Automatic backups recommended

### Reverse Proxy (Nginx)
- Port: 80 (HTTP)
- Handles static files and media
- Proxies to Django app
- Caching enabled

## Common Commands

### View Logs
```bash
# All services
docker-compose logs

# Specific service
docker-compose logs -f web
docker-compose logs -f db
docker-compose logs -f nginx

# Last 100 lines
docker-compose logs --tail=100 web
```

### Access Container Shell
```bash
# Django web container
docker-compose exec web bash

# Database container
docker-compose exec db psql -U postgres
```

### Database Management
```bash
# Backup database
docker-compose exec db pg_dump -U postgres ecommerce_db > backup.sql

# Restore database
docker-compose exec -T db psql -U postgres ecommerce_db < backup.sql

# Access database shell
docker-compose exec db psql -U postgres -d ecommerce_db
```

### Django Management Commands
```bash
# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Run tests
docker-compose exec web python manage.py test

# Create app
docker-compose exec web python manage.py startapp app_name
```

### Container Management
```bash
# View running containers
docker-compose ps

# Stop all services
docker-compose down

# Stop and remove volumes
docker-compose down -v

# Restart services
docker-compose restart

# Restart specific service
docker-compose restart web

# Update and restart
docker-compose pull
docker-compose up -d
```

## Production Setup

### 1. Security Checklist
- [ ] Change SECRET_KEY to a strong value
- [ ] Set DEBUG=False
- [ ] Configure ALLOWED_HOSTS properly
- [ ] Set secure database password
- [ ] Enable SSL/TLS certificates
- [ ] Update CSRF_TRUSTED_ORIGINS
- [ ] Configure allowed origins for CORS

### 2. SSL/TLS Configuration

Using Let's Encrypt with Certbot:

```bash
# Install certbot
sudo apt-get install -y certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --standalone -d yourdomain.com -d www.yourdomain.com

# Update docker-compose.yaml to mount certificates
volumes:
  - /etc/letsencrypt/live/yourdomain.com:/etc/nginx/certs:ro
```

Update nginx.conf for SSL:
```nginx
server {
    listen 443 ssl http2;
    ssl_certificate /etc/nginx/certs/fullchain.pem;
    ssl_certificate_key /etc/nginx/certs/privkey.pem;
    # ... rest of config
}

# Redirect HTTP to HTTPS
server {
    listen 80;
    return 301 https://$server_name$request_uri;
}
```

### 3. Database Backup Strategy

```bash
# Daily backup script
#!/bin/bash
BACKUP_DIR="/backups/ecommerce"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
docker-compose exec -T db pg_dump -U postgres ecommerce_db | \
  gzip > $BACKUP_DIR/backup_$TIMESTAMP.sql.gz

# Keep only last 30 days
find $BACKUP_DIR -name "backup_*.sql.gz" -mtime +30 -delete
```

### 4. Performance Optimization

```yaml
# In docker-compose.yaml
services:
  web:
    environment:
      DJANGO_SETTINGS_MODULE: ecommerce_projet.settings
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
        reservations:
          cpus: '1'
          memory: 1G
```

### 5. Monitoring and Logging

```bash
# Setup centralized logging
docker-compose exec web pip install python-json-logger

# Setup monitoring
docker run -d \
  --name prometheus \
  -p 9090:9090 \
  -v $(pwd)/prometheus.yml:/etc/prometheus/prometheus.yml \
  prom/prometheus
```

## Troubleshooting

### Container Won't Start
```bash
# Check logs
docker-compose logs web

# Rebuild without cache
docker-compose build --no-cache
docker-compose up -d
```

### Database Connection Error
```bash
# Check if database is healthy
docker-compose exec db pg_isready -U postgres

# Reset database
docker-compose down -v
docker-compose up -d
docker-compose exec web python manage.py migrate
```

### Port Already in Use
```bash
# Find what's using the port
sudo lsof -i :80
sudo lsof -i :5432

# Change ports in docker-compose.yaml
ports:
  - "8080:80"  # Instead of 80:80
```

### Static Files Not Loading
```bash
# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Check Nginx logs
docker-compose logs nginx

# Verify volume mounts
docker-compose exec nginx ls /code/staticfiles
```

### Permission Denied Errors
```bash
# Fix permissions
docker-compose exec web chown -R appuser:appuser /code

# Or use sudo
sudo chown -R $USER:$USER .
```

### Out of Memory
```bash
# Clean up Docker resources
docker system prune -a

# Limit memory in docker-compose.yaml
deploy:
  resources:
    limits:
      memory: 2G
```

## Scaling

### Horizontal Scaling
```yaml
# docker-compose.yml with multiple web instances
services:
  web1:
    build: .
    ports:
      - "8001:8000"
  web2:
    build: .
    ports:
      - "8002:8000"
  web3:
    build: .
    ports:
      - "8003:8000"
  nginx:
    # Routes to all web services
```

### Vertical Scaling
Increase container resources in docker-compose.yaml:
```yaml
deploy:
  resources:
    limits:
      cpus: '4'
      memory: 4G
```

## Migration from Old Setup

If migrating from MySQL:

```bash
# Export from old MySQL database
mysqldump -u root -p old_database > old_data.sql

# Import into PostgreSQL
docker-compose exec db psql -U postgres ecommerce_db < old_data.sql

# Run Django migrations
docker-compose exec web python manage.py migrate --fake-initial
```

## Support & Documentation

- **GitHub**: https://github.com/hamzaahrim0/Tp-Django-
- **Django Docs**: https://docs.djangoproject.com/
- **Docker Docs**: https://docs.docker.com/
- **PostgreSQL Docs**: https://www.postgresql.org/docs/

## Updates & Maintenance

### Keep Everything Updated
```bash
# Update Docker images
docker-compose pull

# Update Python packages
docker-compose exec web pip install -U pip
docker-compose exec web pip install -r requirements.txt --upgrade

# Run migrations
docker-compose exec web python manage.py migrate
```

### Regular Maintenance
```bash
# Weekly: Clean up old images and containers
docker image prune
docker container prune

# Monthly: Check security updates
docker scout recommendations

# Monitor disk usage
docker system df
```

---

**Last Updated**: May 2026
**Version**: 2.0.0
**Author**: Hamza Ahrim
