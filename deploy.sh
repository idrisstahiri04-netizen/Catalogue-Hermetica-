#!/bin/bash

# Deployment Script for ZenithCore E-Commerce

set -e

echo "======================================"
echo "ZenithCore Deployment Script"
echo "======================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[✓]${NC} $1"
}

print_error() {
    echo -e "${RED}[✗]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    print_error "Docker is not installed!"
    echo ""
    echo "Installation instructions:"
    echo "1. Ubuntu/Debian:"
    echo "   sudo apt-get update"
    echo "   sudo apt-get install -y docker.io docker-compose"
    echo "   sudo usermod -aG docker \$USER"
    echo ""
    echo "2. macOS:"
    echo "   brew install docker docker-compose"
    echo "   # Install Docker Desktop from https://www.docker.com/products/docker-desktop"
    echo ""
    echo "3. Windows:"
    echo "   Download Docker Desktop from https://www.docker.com/products/docker-desktop"
    exit 1
fi

print_status "Docker is installed"

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    print_error "Docker Compose is not installed!"
    print_warning "Please install Docker Compose first"
    exit 1
fi

print_status "Docker Compose is installed"

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    print_warning ".env file not found. Creating from .env.example..."
    cp .env.example .env
    print_warning "Please update .env with your configuration"
fi

print_status ".env file ready"

# Build and start containers
echo ""
echo "======================================"
echo "Building Docker images..."
echo "======================================"
docker-compose build

echo ""
echo "======================================"
echo "Starting services..."
echo "======================================"
docker-compose up -d

# Wait for database to be ready
print_status "Waiting for database to be ready..."
sleep 5

# Run migrations
echo ""
echo "======================================"
echo "Running database migrations..."
echo "======================================"
docker-compose exec -T web python manage.py migrate

# Create superuser
print_status "Creating superuser..."
docker-compose exec web python manage.py createsuperuser

# Collect static files
print_status "Collecting static files..."
docker-compose exec -T web python manage.py collectstatic --noinput

echo ""
echo "======================================"
echo "Deployment Complete!"
echo "======================================"
echo ""
print_status "Services are running:"
echo "  Web Application: http://localhost"
echo "  Admin Panel: http://localhost/admin"
echo "  API: http://localhost/api"
echo ""
echo "Useful commands:"
echo "  View logs:     docker-compose logs -f web"
echo "  Stop services: docker-compose down"
echo "  Restart:       docker-compose restart"
echo ""
