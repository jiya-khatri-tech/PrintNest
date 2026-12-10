from django.contrib import admin

from .models import WebFAQ, WebPage

admin.site.site_header = "PrintNest Studio"
admin.site.site_title = "PrintNest Admin"
admin.site.index_title = "Store overview"
admin.site.site_url = "/"


@admin.register(WebPage)
class WebPageAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "is_published", "updated_at")
    list_editable = ("is_published",)
    list_filter = ("is_published",)
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "summary", "body")


@admin.register(WebFAQ)
class WebFAQAdmin(admin.ModelAdmin):
    list_display = ("question", "position", "is_published", "updated_at")
    list_editable = ("position", "is_published")
    list_filter = ("is_published",)
    search_fields = ("question", "answer")
    ordering = ("position", "question")
