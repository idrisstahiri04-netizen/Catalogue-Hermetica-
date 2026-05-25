from io import StringIO
from tempfile import TemporaryDirectory

from decimal import Decimal

from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from django.test.utils import override_settings

from .catalog import HERMETICA_CATALOG
from .models import Category, Product


class ProductViewsTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="PC")
        self.product = Product.objects.create(
            name="Gaming Chair",
            author="Auteur Test",
            description="Comfortable chair",
            price=Decimal("199.99"),
            stock=5,
            category=self.category,
        )

    def test_product_list_renders_products(self):
        response = self.client.get(reverse("product_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)

    def test_cart_requires_authentication(self):
        response = self.client.get(reverse("cart"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_add_to_cart_persists_session_data(self):
        user = User.objects.create_user(username="samir", password="test-pass-123")
        self.client.force_login(user)

        response = self.client.post(reverse("add_to_cart", args=[self.product.id]))

        self.assertRedirects(response, reverse("cart"))
        self.assertEqual(self.client.session["cart"][str(self.product.id)], 1)


class SeedStoreCommandTests(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.temp_media_dir = TemporaryDirectory()
        cls.override = override_settings(MEDIA_ROOT=cls.temp_media_dir.name)
        cls.override.enable()

    @classmethod
    def tearDownClass(cls):
        cls.override.disable()
        cls.temp_media_dir.cleanup()
        super().tearDownClass()

    def test_seed_store_creates_demo_catalog(self):
        output = StringIO()

        call_command("seed_store", stdout=output)

        self.assertEqual(Product.objects.count(), len(HERMETICA_CATALOG))
        self.assertTrue(Product.objects.filter(name="Corpus Hermeticum", author="Hermes Trismegistus").exists())
        self.assertGreaterEqual(Category.objects.count(), 4)
        self.assertIn("Catalogue Hermetica charge avec succes", output.getvalue())
