import pgvector.django
from pgvector.django import VectorExtension
from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0003_product_author'),
    ]

    operations = [
        # Active l'extension pgvector (no-op automatique hors PostgreSQL).
        VectorExtension(),
        migrations.AddField(
            model_name='product',
            name='description_embedding',
            field=pgvector.django.VectorField(
                blank=True, dimensions=384, editable=False, null=True
            ),
        ),
    ]
