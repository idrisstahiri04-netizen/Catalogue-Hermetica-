from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountViewsTests(TestCase):
    def test_signup_creates_user_and_logs_them_in(self):
        response = self.client.post(
            reverse("signup"),
            {
                "username": "hamza",
                "email": "hamza@example.com",
                "password1": "Strong-pass-123",
                "password2": "Strong-pass-123",
            },
        )

        self.assertRedirects(response, reverse("profile"))
        self.assertTrue(User.objects.filter(username="hamza").exists())
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_profile_requires_authentication(self):
        response = self.client.get(reverse("profile"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)
