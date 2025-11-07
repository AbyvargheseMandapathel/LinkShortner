from django.contrib import admin
from .models import LinkAnalytics


@admin.register(LinkAnalytics)
class LinkAnalyticsAdmin(admin.ModelAdmin):
    list_display = ('link', 'ip_address', 'timestamp')
    list_filter = ('timestamp',)
    search_fields = ('link__short_code', 'ip_address')
    readonly_fields = ('link', 'ip_address', 'user_agent', 'timestamp')