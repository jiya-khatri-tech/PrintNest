from django.urls import re_path

from . import views

urlpatterns = [
    re_path(r"^home/?$", views.public_home_api, name="public-home-api"),
    re_path(r"^pages/?$", views.public_pages_api, name="public-pages-api"),
    re_path(r"^faqs/?$", views.public_faqs_api, name="public-faqs-api"),
]
