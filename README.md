# Hermetica Store

Hermetica Store is a Django bookstore focused on hermetic philosophy, alchemy, and esoteric studies. It includes authentication, cart flows, admin management, Docker deployment, and a seeded catalog of real hermetic titles with cover art.

## Features

- ✅ Hermetic book catalog with themed collections
- ✅ Shopping cart functionality
- ✅ User authentication and profiles
- ✅ Admin dashboard for books and collections
- ✅ Seed command with a curated Hermetica catalog
- ✅ Responsive design
- ✅ Docker deployment ready
- ✅ PostgreSQL database
- ✅ Nginx reverse proxy
- ✅ Static file and media management

## Tech Stack

- **Backend**: Django 6.0.4
- **Database**: PostgreSQL
- **Web Server**: Nginx
- **Containerization**: Docker & Docker Compose
- **Python**: 3.12+

## Local Development Setup

### Prerequisites
- Python 3.12+
- pip
- virtualenv (recommended)

### Installation Steps

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ecommerce_projet.git
cd ecommerce_projet
```

2. **Create and activate virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Create .env file**
```bash
cp .env.example .env
```

5. **Run migrations**
```bash
python manage.py migrate
```

6. **Create superuser**
```bash
python manage.py createsuperuser
```

7. **Seed the catalog**
```bash
python manage.py seed_store
```

8. **Run development server**
```bash
python manage.py runserver
```

Visit `http://localhost:8000` in your browser.

## Docker Deployment

### Prerequisites
- Docker
- Docker Compose

### Quick Start

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ecommerce_projet.git
cd ecommerce_projet
```

2. **Create .env file**
```bash
cp .env.example .env
# Update .env with your configuration
```

3. **Build and start containers**
```bash
docker compose up -d --build
```

The web container runs migrations and collects static files on startup.

4. **Seed the Hermetica catalog**
```bash
docker compose exec web python manage.py seed_store
```

5. **Create superuser**
```bash
docker compose exec web python manage.py createsuperuser
```

Alternatively, run the deployment helper:
```bash
./deploy.sh
```

6. **Access the application**
- Web: `http://localhost`
- Admin: `http://localhost/admin`

### Useful Docker Commands

```bash
# View logs
docker compose logs -f web

# Access container shell
docker compose exec web bash

# Stop containers
docker compose down

# Rebuild images
docker compose build --no-cache

# View running containers
docker compose ps
```

## Project Structure

```
ecommerce_projet/
├── ecommerce_projet/     # Main project settings
│   ├── settings.py       # Django configuration
│   ├── urls.py          # Main URL router
│   └── wsgi.py          # WSGI application
├── products/             # Products app
│   ├── models.py        # Product & Category models
│   ├── views.py         # Product views
│   ├── urls.py          # Product URLs
│   └── templates/       # Product templates
├── accounts/            # Accounts app
│   ├── views.py         # Authentication views
│   ├── forms.py         # Registration form
│   └── templates/       # Account templates
├── media/               # Runtime uploaded media
├── products/catalog_assets/ # Versioned demo book covers
├── staticfiles/         # Static files (CSS, JS)
├── docker-compose.yaml  # Docker configuration
├── Dockerfile          # Docker image definition
├── nginx.conf          # Nginx configuration
└── requirements.txt    # Python dependencies
```

## Key Improvements Made

### Code Quality
- ✅ Added pagination to product lists
- ✅ Enhanced admin interface with filters and search
- ✅ Improved error handling and validation
- ✅ Better code documentation with docstrings
- ✅ Security improvements (HTTPS, CSRF, secure cookies)

### Database
- ✅ Added updated_at timestamps
- ✅ Database indexes for better performance
- ✅ Unique constraints where appropriate
- ✅ Model meta options for ordering

### Django Features
- ✅ Pagination (12 items per page)
- ✅ Related products on product detail
- ✅ Cart update quantity functionality
- ✅ Clear cart functionality
- ✅ Proper login required decorators

### Docker & Deployment
- ✅ Multi-container setup (Django, PostgreSQL, Nginx)
- ✅ Health checks for database
- ✅ Volume management for persistent data
- ✅ Environment variable support
- ✅ Static file handling

### Security
- ✅ Environment variable configuration
- ✅ Debug disabled in production
- ✅ HTTPS/SSL ready
- ✅ HSTS headers configured
- ✅ Secure session cookies

## Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1,yourdomain.com
DB_NAME=ecommerce_db
DB_USER=postgres
DB_PASSWORD=secure_password_here
```

## Catalog Sources

The demo catalog was curated from Open Library search and cover endpoints, then imported into local catalog assets for reliable Docker seeding:

- Open Library book pages: `openlibrary.org/books/...`
- Open Library covers: `covers.openlibrary.org`

## Recommended Final Steps

- Set a strong `SECRET_KEY` in `.env`
- Run `docker compose exec web python manage.py migrate`
- Run `docker compose exec web python manage.py seed_store`
- Create or update your superuser
- Commit and push once the UI and seeded data look correct

## Troubleshooting

### Database Connection Error
```bash
# Check if PostgreSQL container is running
docker compose ps

# Check logs
docker compose logs db
```

### Static Files Not Loading
```bash
# Collect static files
docker compose exec web python manage.py collectstatic --noinput

# Restart Nginx
docker compose restart nginx
```

### Permission Issues
```bash
# Fix file permissions
docker compose exec web chown -R appuser:appuser /code
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support, email support@zenithcore.com or open an issue on GitHub.

## Author

Hamza Ahrim - E-Commerce Platform Development

---

**Last Updated**: May 2026
**Version**: 2.0.0 - Production Ready
