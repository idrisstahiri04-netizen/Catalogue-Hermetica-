FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV APP_HOME=/code

WORKDIR $APP_HOME

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    mysql-client \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Copy project files
COPY . .

# Collect static files
RUN python manage.py collectstatic --noinput --clear

# Create a non-root user
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /code

USER appuser

# Expose port
EXPOSE 8000

# Run gunicorn
CMD ["gunicorn", "ecommerce_projet.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "4"]
