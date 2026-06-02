from django.db import models
from pgvector.django import VectorField

from .embeddings import EMBEDDING_DIMENSIONS, embed_text


class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Catégories'

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=255)
    author = models.CharField(max_length=255, blank=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', null=True, blank=True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    # Vecteur sémantique de l'ouvrage (titre + auteur + description).
    description_embedding = VectorField(
        dimensions=EMBEDDING_DIMENSIONS, null=True, blank=True, editable=False
    )

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['category']),
            models.Index(fields=['is_active']),
        ]

    def __str__(self):
        return self.name

    def is_available(self):
        return self.stock > 0 and self.is_active

    def embedding_source_text(self):
        """Texte combiné servant de base au vecteur sémantique."""
        parts = [self.name, self.author, self.description]
        return "\n".join(part for part in parts if part)

    def save(self, *args, **kwargs):
        """Régénère le vecteur sémantique à chaque sauvegarde.

        Passer ``update_embedding=False`` pour sauvegarder sans recalculer
        (utile lors du backfill en masse). Si le modèle NLP est indisponible
        (ex. environnement local sans dépendances), la sauvegarde n'échoue pas.
        """
        update_embedding = kwargs.pop("update_embedding", True)
        if update_embedding:
            try:
                self.description_embedding = embed_text(self.embedding_source_text())
            except Exception:
                pass
        super().save(*args, **kwargs)
