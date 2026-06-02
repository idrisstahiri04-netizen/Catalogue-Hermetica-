FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV APP_HOME=/code

WORKDIR $APP_HOME

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu && \
    pip install --no-cache-dir -r requirements.txt

# Pré-télécharge le modèle NLP dans l'image (évite un download lent au 1er appel).
ENV HF_HOME=/code/.cache/huggingface
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')"

COPY . .

RUN useradd -m -u 1000 appuser && \
    mkdir -p /code/staticfiles /code/media && \
    chown -R appuser:appuser /code

USER appuser

EXPOSE 8000

CMD ["gunicorn", "ecommerce_projet.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--timeout", "60"]
