from django.contrib import admin

from .models import WebAddress, WebOrder, WebOrderItem


@admin.register(WebAddress)
class WebAddressAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "user",
        "city",
        "country",
        "is_default",
        "updated_at",
    )
    list_filter = ("country", "is_default")
    list_select_related = ("user",)
    search_fields = ("full_name", "phone", "postal_code", "city", "user__username")


@admin.register(WebOrder)
class WebOrderAdmin(admin.ModelAdmin):
    list_display = (
        "number",
        "user",
        "status",
        "payment_status",
        "total",
        "created_at",
    )
    list_editable = ("status", "payment_status")
    list_filter = ("status", "payment_status", "created_at")
    list_select_related = ("user",)
    search_fields = ("number", "user__username")


@admin.register(WebOrderItem)
class WebOrderItemAdmin(admin.ModelAdmin):
    list_display = ("order", "product_name", "product", "quantity", "unit_price")
    list_select_related = ("order", "product")
    search_fields = ("order__number", "product__name", "product_name")
