# ZenithCore E-Commerce Platform

A modern, scalable Django e-commerce platform with product management, shopping cart, and user authentication.

## Features

- ✅ Product catalog with categories
- ✅ Shopping cart functionality
- ✅ User authentication and profiles
- ✅ Admin dashboard with advanced controls
- ✅ Pagination and product filtering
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
- **Python**: 3.11+

## Local Development Setup

### Prerequisites
- Python 3.11+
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

7. **Run development server**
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
docker-compose up -d
```

4. **Run migrations**
```bash
docker-compose exec web python manage.py migrate
```

5. **Create superuser**
```bash
docker-compose exec web python manage.py createsuperuser
```

6. **Access the application**
- Web: `http://localhost`
- Admin: `http://localhost/admin`

### Useful Docker Commands

```bash
# View logs
docker-compose logs -f web

# Access container shell
docker-compose exec web bash

# Stop containers
docker-compose down

# Rebuild images
docker-compose build --no-cache

# View running containers
docker-compose ps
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
├── images/              # Product images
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

## Admin Interface

Access the admin panel at `/admin` with superuser credentials.

### Admin Features
- Full product management
- Category management with product counts
- Stock status indicators
- Advanced filtering and search
- Bulk actions

## API Endpoints

### Products
- `GET /` - Product list with pagination
- `GET /<product_id>/` - Product detail
- `GET /categories/` - Category list
- `GET /categories/<category_id>/` - Category products

### Shopping Cart
- `GET /cart/` - View cart
- `POST /cart/add/<product_id>/` - Add to cart
- `POST /cart/remove/<product_id>/` - Remove from cart
- `POST /cart/update/<product_id>/` - Update quantity
- `POST /cart/clear/` - Clear cart

### Accounts
- `GET /accounts/signup/` - Sign up
- `GET /accounts/login/` - Login
- `GET /accounts/logout/` - Logout
- `GET /accounts/profile/` - User profile

## Performance Optimizations

- Database query optimization with select_related
- Static file caching with Nginx
- Database connection pooling
- Gzip compression enabled
- Image lazy loading ready

## Security Checklist for Production

- [ ] Change SECRET_KEY
- [ ] Set DEBUG=False
- [ ] Configure ALLOWED_HOSTS properly
- [ ] Use environment variables for sensitive data
- [ ] Enable SSL/TLS certificates
- [ ] Configure secure database credentials
- [ ] Run security checks: `python manage.py check --deploy`
- [ ] Keep dependencies updated

## Troubleshooting

### Database Connection Error
```bash
# Check if PostgreSQL container is running
docker-compose ps

# Check logs
docker-compose logs db
```

### Static Files Not Loading
```bash
# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Restart Nginx
docker-compose restart nginx
```

### Permission Issues
```bash
# Fix file permissions
docker-compose exec web chown -R appuser:appuser /code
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
