from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.templatetags.static import static
from django.views.decorators.http import require_GET

from catalog.models import WebCollection, WebProduct, WebReview

from .models import WebFAQ, WebPage


def home(request):
    featured_products = list(
        WebProduct.objects.filter(is_active=True, is_featured=True)
        .select_related("collection")
        .order_by("name")[:4]
    )
    collections = list(
        WebCollection.objects.filter(is_active=True).order_by("name")[:3]
    )
    reviews = list(
        WebReview.objects.filter(status=WebReview.Status.APPROVED)
        .select_related("product", "user")
        .order_by("-created_at")[:5]
    )
    faqs = list(
        WebFAQ.objects.filter(is_published=True).order_by("position", "question")
    )
    return render(
        request,
        "content/home.html",
        {
            "featured_products": featured_products,
            "collections": collections,
            "reviews": reviews,
            "faqs": faqs,
        },
    )


def our_story(request):
    page = get_object_or_404(WebPage, slug="our-story", is_published=True)
    return render(request, "content/page.html", {"page": page})


@require_GET
def public_home_api(request):
    products = WebProduct.objects.filter(
        is_active=True, is_featured=True
    ).select_related("collection").order_by("name")[:4]
    collections = WebCollection.objects.filter(
        is_active=True
    ).order_by("name")[:3]
    reviews = WebReview.objects.filter(
        status=WebReview.Status.APPROVED
    ).select_related("product", "user").order_by("-created_at")[:5]
    faqs = WebFAQ.objects.filter(is_published=True).order_by(
        "position", "question"
    )

    return JsonResponse(
        {
            "hero": {
                "title": "Good ideas deserve to be made.",
                "subtitle": (
                    "Thoughtful 3D-printed objects for your home, desk, "
                    "and next big idea."
                ),
                "image": request.build_absolute_uri(
                    static("content/images/hero.svg")
                ),
                "buttons": [
                    {"label": "Shop featured", "url": "/#featured"},
                    {"label": "Our story", "url": "/our-story/"},
                ],
            },
            "featured_products": [
                {
                    "id": product.pk,
                    "name": product.name,
                    "slug": product.slug,
                    "description": product.description,
                    "price": str(product.price),
                    "image": (
                        request.build_absolute_uri(product.image.url)
                        if product.image
                        else None
                    ),
                    "collection": (
                        product.collection.name if product.collection else None
                    ),
                }
                for product in products
            ],
            "collections": [
                {
                    "id": collection.pk,
                    "name": collection.name,
                    "slug": collection.slug,
                    "description": collection.description,
                    "image": (
                        request.build_absolute_uri(collection.image.url)
                        if collection.image
                        else None
                    ),
                }
                for collection in collections
            ],
            "reviews": [
                {
                    "id": review.pk,
                    "product": review.product.name,
                    "rating": review.rating,
                    "title": review.title,
                    "body": review.body,
                    "reviewer": (
                        review.user.get_full_name() or review.user.get_username()
                    ),
                }
                for review in reviews
            ],
            "faqs": [
                {
                    "id": faq.pk,
                    "question": faq.question,
                    "answer": faq.answer,
                }
                for faq in faqs
            ],
        }
    )


@require_GET
def public_pages_api(request):
    pages = WebPage.objects.filter(is_published=True).order_by("title")
    return JsonResponse(
        {
            "pages": [
                {
                    "slug": page.slug,
                    "title": page.title,
                    "summary": page.summary,
                    "body": page.body,
                    "updated_at": page.updated_at.isoformat(),
                    "url": f"/{page.slug}/",
                }
                for page in pages
            ]
        }
    )


@require_GET
def public_faqs_api(request):
    faqs = WebFAQ.objects.filter(is_published=True).order_by(
        "position", "question"
    )
    return JsonResponse(
        {
            "faqs": [
                {
                    "id": faq.pk,
                    "question": faq.question,
                    "answer": faq.answer,
                }
                for faq in faqs
            ]
        }
    )
