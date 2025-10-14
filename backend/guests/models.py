from django.db import models
from backend.weddings.models import Wedding

class Guest(models.Model):
    RSVP_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
    ]

    wedding = models.ForeignKey(Wedding, on_delete=models.CASCADE, related_name='guests')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    rsvp_status = models.CharField(max_length=10, choices=RSVP_STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.rsvp_status})"
