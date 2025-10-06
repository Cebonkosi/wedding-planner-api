# weddings/urls.py
from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import WeddingViewSet

router = DefaultRouter()
router.register(r"", WeddingViewSet, basename="weddings")

urlpatterns = router.urls
