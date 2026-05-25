from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand

from products.catalog import HERMETICA_CATALOG
from products.models import Category, Product


class Command(BaseCommand):
    help = "Reset the demo catalog and populate Hermetica Store with hermetic philosophy books."

    def handle(self, *args, **options):
        asset_root = Path(settings.BASE_DIR) / "products" / "catalog_assets"
        media_root = Path(settings.MEDIA_ROOT) / "products"
        media_root.mkdir(parents=True, exist_ok=True)

        for existing_cover in media_root.iterdir():
            if existing_cover.is_file():
                existing_cover.unlink()

        Product.objects.all().delete()
        Category.objects.all().delete()

        created_products = 0

        for item in HERMETICA_CATALOG:
            category, _ = Category.objects.update_or_create(
                name=item["category"],
                defaults={"description": item["category_description"]},
            )

            product, _ = Product.objects.update_or_create(
                name=item["name"],
                defaults={
                    "author": item["author"],
                    "description": item["description"],
                    "price": item["price"],
                    "stock": item["stock"],
                    "category": category,
                    "is_active": True,
                },
            )

            image_name = item["image"]
            image_path = asset_root / image_name

            if image_path.exists():
                desired_name = f"products/{image_name}"
                if product.image.name != desired_name:
                    with image_path.open("rb") as image_file:
                        product.image.save(image_name, File(image_file), save=False)
            product.save()
            created_products += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Catalogue Hermetica charge avec succes: {created_products} livre(s) importes."
            )
        )
