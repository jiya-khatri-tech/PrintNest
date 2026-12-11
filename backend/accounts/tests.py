from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from catalog.models import WebProduct


class AccountEntryTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="maker",
            password="test-password",
            email="maker@example.com",
        )

    def test_protected_pages_redirect_to_login_and_keep_requested_page(self):
        protected_pages = (
            reverse("accounts:orders"),
            reverse("accounts:write-review"),
            reverse("accounts:profile"),
        )
        for path in protected_pages:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertRedirects(
                    response,
                    f"{reverse('accounts:login')}?next={path}",
                    fetch_redirect_response=False,
                )

    def test_login_returns_user_to_the_requested_page(self):
        response = self.client.post(
            f"{reverse('accounts:login')}?next={reverse('accounts:orders')}",
            {"username": "maker", "password": "test-password"},
        )

        self.assertRedirects(
            response,
            reverse("accounts:orders"),
            fetch_redirect_response=False,
        )

    def test_login_rejects_external_return_url(self):
        response = self.client.post(
            reverse("accounts:login"),
            {
                "username": "maker",
                "password": "test-password",
                "next": "https://example.com/",
            },
        )

        self.assertRedirects(
            response,
            reverse("accounts:profile"),
            fetch_redirect_response=False,
        )

    def test_inactive_account_sees_blocked_message(self):
        self.user.is_active = False
        self.user.save(update_fields=["is_active"])

        response = self.client.post(
            reverse("accounts:login"),
            {"username": "maker", "password": "test-password"},
        )

        self.assertEqual(response.status_code, 403)
        self.assertContains(response, "Account blocked. Contact support.", status_code=403)

    def test_account_pages_render_for_signed_in_user(self):
        WebProduct.objects.create(
            name="Little vase",
            slug="little-vase",
            sku="PN-REVIEW-001",
            price="12.50",
            is_active=True,
        )
        self.client.force_login(self.user)

        for name in ("accounts:orders", "accounts:write-review", "accounts:profile"):
            with self.subTest(name=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_session_expired_and_access_denied_pages_are_available(self):
        expired = self.client.get(reverse("accounts:session-expired"))
        denied = self.client.get(reverse("accounts:access-denied"))

        self.assertEqual(expired.status_code, 401)
        self.assertContains(expired, "Your session has", status_code=401)
        self.assertEqual(denied.status_code, 403)
        self.assertContains(denied, "You don’t have permission", status_code=403)
