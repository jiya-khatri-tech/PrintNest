from django.contrib import admin

from .models import WebCollection, WebProduct, WebReview


@admin.register(WebCollection)
class WebCollectionAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "updated_at")
    list_filter = ("is_active",)
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name", "slug")


@admin.register(WebProduct)
class WebProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "sku",
        "collection",
        "price",
        "stock_quantity",
        "is_featured",
        "is_active",
        "updated_at",
    )
    list_editable = ("price", "stock_quantity", "is_featured", "is_active")
    list_filter = ("is_active", "collection")
    list_select_related = ("collection",)
    search_fields = ("name", "sku", "slug")


@admin.register(WebReview)
class WebReviewAdmin(admin.ModelAdmin):
    list_display = ("product", "user", "rating", "status", "created_at")
    list_editable = ("status",)
    list_filter = ("status", "rating")
    list_select_related = ("product", "user")
    search_fields = ("product__name", "user__username", "body")
