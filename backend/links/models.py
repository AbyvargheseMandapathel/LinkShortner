from django.db import models
from users.models import User
import random
import string

class ShortLink(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    original_url = models.URLField()
    short_code = models.CharField(max_length=15, unique=True)
    custom_code = models.CharField(max_length=15, unique=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    total_clicks = models.PositiveIntegerField(default=0)
    
    def save(self, *args, **kwargs):
        if not self.short_code:
            self.short_code = self.generate_short_code()
        super().save(*args, **kwargs)
    
    @classmethod
    def generate_short_code(cls):
        """Generate a unique short code"""
        while True:
            code = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
            if not cls.objects.filter(short_code=code).exists():
                return code
    
    def __str__(self):
        return f"{self.short_code} -> {self.original_url}"