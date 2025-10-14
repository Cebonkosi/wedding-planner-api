# weddings/models.py
from django.db import models
from django.conf import settings

class Wedding(models.Model):
    title = models.CharField(max_length=255)
    date = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=255, blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, related_name="weddings", on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"{self.title} ({self.date})" if self.date else self.title
