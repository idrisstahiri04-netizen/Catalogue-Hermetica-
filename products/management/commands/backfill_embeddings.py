"""Génère les vecteurs sémantiques des ouvrages existants.

Usage :
    python manage.py backfill_embeddings          # uniquement les manquants
    python manage.py backfill_embeddings --all     # tous, même déjà calculés
"""
from django.core.management.base import BaseCommand

from products.embeddings import embed_text
from products.models import Product


class Command(BaseCommand):
    help = "Calcule le champ description_embedding des produits."

    def add_arguments(self, parser):
        parser.add_argument(
            '--all',
            action='store_true',
            help="Recalcule tous les vecteurs, y compris ceux déjà présents.",
        )

    def handle(self, *args, **options):
        products = Product.objects.all()
        if not options['all']:
            products = products.filter(description_embedding__isnull=True)

        total = products.count()
        if not total:
            self.stdout.write(self.style.SUCCESS("Aucun vecteur à générer."))
            return

        self.stdout.write(f"Génération de {total} vecteur(s)...")
        done = 0
        for product in products.iterator():
            product.description_embedding = embed_text(product.embedding_source_text())
            product.save(update_fields=['description_embedding'], update_embedding=False)
            done += 1
            if done % 25 == 0:
                self.stdout.write(f"  {done}/{total}")

        self.stdout.write(self.style.SUCCESS(f"Terminé : {done} vecteur(s) générés."))
