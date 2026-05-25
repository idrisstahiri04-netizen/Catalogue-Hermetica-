# Hermetica Store

Une librairie Django dédiée à la philosophie hermétique, l'alchimie et les études ésotériques.

![Hermetica Store](<des screens/home.png>)

---

## Stack

- **Backend** — Django 6.0.4
- **Database** — PostgreSQL
- **Web Server** — Nginx
- **Containers** — Docker & Docker Compose
- **Python** — 3.12+

---

## Screenshots

### Page d'accueil
![Accueil](<des screens/home.png>)

### Catalogue
![Catalogue](<des screens/catalogue.png>)

### Espace personnel
![Mon espace](<des screens/profile.png>)

---

## Architecture du projet

```
Catalogue-Hermetica-/
│
├── ecommerce_projet/          # Configuration principale Django
│   ├── settings.py            # Paramètres (DB, static, sécurité)
│   ├── urls.py                # Routage principal
│   └── wsgi.py                # Point d'entrée WSGI
│
├── products/                  # App catalogue
│   ├── models.py              # Modèles Product & Category
│   ├── views.py               # Vues catalogue, détail, collections
│   ├── urls.py                # Routes /products/
│   ├── admin.py               # Interface admin personnalisée
│   └── templates/products/    # Templates HTML
│
├── accounts/                  # App authentification
│   ├── views.py               # Login, logout, register, profil
│   ├── forms.py               # Formulaire d'inscription
│   └── templates/accounts/    # Templates HTML
│
├── des screens/               # Screenshots du projet
│
├── media/                     # Images uploadées (runtime)
├── staticfiles/               # CSS, JS, fonts
│
├── Dockerfile                 # Image Docker Django
├── docker-compose.yaml        # Services web + db + nginx
├── nginx.conf                 # Config reverse proxy
├── .env.example               # Variables d'environnement (modèle)
└── requirements.txt           # Dépendances Python
```

---

## Lancer le projet

### Avec Docker (recommandé)

```bash
git clone https://github.com/hamzaahrim0/Catalogue-Hermetica-.git
cd Catalogue-Hermetica-
cp .env.example .env
docker compose up -d --build
docker compose exec web python manage.py seed_store
docker compose exec web python manage.py createsuperuser
```

- **Site** → http://localhost  
- **Admin** → http://localhost/admin

### En local (développement)

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_store
python manage.py createsuperuser
python manage.py runserver
```

- **Site** → http://localhost:8000  
- **Admin** → http://localhost:8000/admin

---

## Variables d'environnement

Copier `.env.example` en `.env` et renseigner :

```env
DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=ecommerce_db
DB_USER=postgres
DB_PASSWORD=your-password
```

---

## Fonctionnalités

- Catalogue de livres hermétiques avec couvertures
- Panier d'achat (ajout, modification, suppression)
- Authentification et espace personnel
- Interface admin Django
- Pagination et produits associés
- Déploiement Docker prêt pour la production

---

## Commandes Docker utiles

```bash
docker compose logs -f web          # Logs en temps réel
docker compose exec web bash        # Shell dans le conteneur
docker compose down                 # Arrêter les services
docker compose build --no-cache     # Rebuild complet
```

---

## Auteur

**Hamza Ahrim** — [github.com/hamzaahrim0](https://github.com/hamzaahrim0)
