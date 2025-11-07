from django.db import models
from links.models import ShortLink


class LinkAnalytics(models.Model):
    link = models.ForeignKey(ShortLink, on_delete=models.CASCADE)
    ip_address = models.GenericIPAddressField()
    user_agent = models.CharField(max_length=255)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Analytics for {self.link.short_code} - {self.ip_address} - {self.timestamp}"