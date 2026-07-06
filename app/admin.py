from django.contrib import admin

from .models import NewsletterSubscriber


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "status", "owner", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("name", "slug", "description")
    readonly_fields = ("created_at", "updated_at")
