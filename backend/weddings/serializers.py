# weddings/serializers.py
from rest_framework import serializers
from .models import Wedding

class WeddingSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source="owner.username")

    class Meta:
        model = Wedding
        fields = ["id", "title", "date", "location", "owner", "created_at", "updated_at"]
