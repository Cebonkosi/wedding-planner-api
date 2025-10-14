from django.contrib import admin
from .models import Wedding

@admin.register(Wedding)
class WeddingAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "owner", "created_at")
    search_fields = ("title", "owner__username")
