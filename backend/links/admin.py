from django.contrib import admin
from .models import ShortLink


@admin.register(ShortLink)
class ShortLinkAdmin(admin.ModelAdmin):
    list_display = ('short_code', 'original_url', 'user', 'created_at', 'total_clicks')
    list_filter = ('created_at', 'user')
    search_fields = ('short_code', 'original_url', 'custom_code')
    readonly_fields = ('short_code', 'created_at')