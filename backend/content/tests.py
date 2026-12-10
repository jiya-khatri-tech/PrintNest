from django.contrib.auth import get_user_model
from django.test import TestCase

from catalog.models import WebCollection, WebProduct, WebReview

from .models import WebFAQ, WebPage


class PublicContentTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="maker", password="test-password"
        )
        self.collection = WebCollection.objects.create(
            name="Desk friends", slug="desk-friends"
        )
        self.product = WebProduct.objects.create(
            collection=self.collection,
            name="Cable keeper",
            slug="cable-keeper",
            sku="PN-001",
            price="12.50",
            is_featured=True,
        )
        WebProduct.objects.create(
            name="Hidden product",
            slug="hidden-product",
            sku="PN-002",
            price="8.00",
            is_active=False,
            is_featured=True,
        )
        WebReview.objects.create(
            product=self.product,
            user=self.user,
            rating=5,
            body="A lovely little addition to my desk.",
            status=WebReview.Status.APPROVED,
        )
        WebReview.objects.create(
            product=self.product,
            user=self.user,
            rating=1,
            body="This review is not published.",
            status=WebReview.Status.PENDING,
        )
        WebPage.objects.update_or_create(
            slug="our-story",
            defaults={
                "title": "Our Story",
                "summary": "How we got started.",
                "body": "It started with an idea.",
                "is_published": True,
            },
        )
        WebPage.objects.create(
            slug="draft",
            title="Draft",
            body="Not ready for visitors.",
            is_published=False,
        )
        WebFAQ.objects.create(
            question="Can I ask about a custom idea?",
            answer="Custom ideas are welcome.",
            position=0,
            is_published=True,
        )
        WebFAQ.objects.create(
            question="Unpublished question",
            answer="This answer is not public.",
            position=0,
            is_published=False,
        )

    def test_public_home_api_returns_only_public_catalog_content(self):
        response = self.client.get("/api/public/home")

        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(len(payload["featured_products"]), 1)
        self.assertEqual(payload["featured_products"][0]["slug"], "cable-keeper")
        self.assertEqual([item["name"] for item in payload["collections"]], ["Desk friends"])
        self.assertEqual(len(payload["reviews"]), 1)
        self.assertEqual(payload["reviews"][0]["rating"], 5)
        self.assertTrue(payload["hero"]["image"].endswith("/static/content/images/hero.svg"))
        self.assertEqual(len(payload["hero"]["buttons"]), 2)
        self.assertIn(
            "Can I ask about a custom idea?",
            [faq["question"] for faq in payload["faqs"]],
        )

    def test_public_faq_api_returns_only_published_answers_in_order(self):
        response = self.client.get("/api/public/faqs")

        self.assertEqual(response.status_code, 200)
        faqs = response.json()["faqs"]
        questions = [faq["question"] for faq in faqs]
        self.assertEqual(questions[0], "Can I ask about a custom idea?")
        self.assertNotIn("Unpublished question", questions)
        self.assertIn("What is 3D printing?", questions)

    def test_homepage_renders_faq_section(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Frequently asked questions")
        self.assertContains(response, "What is 3D printing?")

    def test_public_pages_api_excludes_unpublished_pages(self):
        response = self.client.get("/api/public/pages")

        self.assertEqual(response.status_code, 200)
        pages = response.json()["pages"]
        self.assertEqual([page["slug"] for page in pages], ["our-story"])
        self.assertEqual(pages[0]["body"], "It started with an idea.")

    def test_our_story_page_renders_published_content(self):
        response = self.client.get("/our-story/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "It started with an idea.")

    def test_public_api_endpoints_only_accept_get(self):
        self.assertEqual(self.client.post("/api/public/home").status_code, 405)
        self.assertEqual(self.client.post("/api/public/pages").status_code, 405)
        self.assertEqual(self.client.post("/api/public/faqs").status_code, 405)
