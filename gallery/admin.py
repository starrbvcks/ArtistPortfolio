from django.contrib import admin

from .models import Artwork


@admin.register(Artwork)
class ArtworkAdmin(admin.ModelAdmin):
    list_display = ("title", "year", "medium", "featured", "is_visible", "order")
    list_editable = ("featured", "is_visible", "order")
    list_filter = ("featured", "is_visible", "year")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "medium", "description")
