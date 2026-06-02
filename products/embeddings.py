"""Oracle Sémantique : génération d'embeddings pour la recherche par le sens.

Le modèle NLP (sentence-transformers) est lourd à charger : on l'instancie une
seule fois, à la demande, et on le réutilise pour toutes les requêtes du process.
"""
from functools import lru_cache

# paraphrase-multilingual-MiniLM-L12-v2 produit des vecteurs de dimension 384.
EMBEDDING_DIMENSIONS = 384
MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"


@lru_cache(maxsize=1)
def get_model():
    """Charge (puis met en cache) le modèle sentence-transformers."""
    from sentence_transformers import SentenceTransformer

    return SentenceTransformer(MODEL_NAME)


def embed_text(text):
    """Transforme un texte en vecteur normalisé (liste de floats), ou None si vide.

    Les vecteurs sont normalisés (norme L2 = 1) pour que la distance cosinus se
    comporte bien côté PostgreSQL/pgvector.
    """
    if not text or not text.strip():
        return None
    vector = get_model().encode(text, normalize_embeddings=True)
    return vector.tolist()


def cosine_similarity(a, b):
    """Similarité cosinus entre deux vecteurs (listes ou tableaux numpy).

    Utilisée par le fallback Python de l'Oracle quand la base ne supporte pas
    pgvector (ex. SQLite en développement local). Renvoie une valeur dans
    [-1, 1] ; plus c'est grand, plus les vecteurs sont proches.
    """
    import math

    dot = 0.0
    norm_a = 0.0
    norm_b = 0.0
    for x, y in zip(a, b):
        dot += x * y
        norm_a += x * x
        norm_b += y * y
    if norm_a == 0.0 or norm_b == 0.0:
        return -1.0
    return dot / (math.sqrt(norm_a) * math.sqrt(norm_b))
