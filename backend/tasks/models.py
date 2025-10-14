from django.db import models
from backend.weddings.models import Wedding

class Task(models.Model):
    wedding = models.ForeignKey(Wedding, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    due_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} ({'Done' if self.completed else 'Pending'})"
