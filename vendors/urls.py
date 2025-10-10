from rest_framework.routers import DefaultRouter
from .views import VendorCategoryViewSet, VendorViewSet, BudgetItemViewSet

router = DefaultRouter()
router.register('categories', VendorCategoryViewSet, basename='vendor-category')
router.register('vendors', VendorViewSet, basename='vendor')
router.register('budget', BudgetItemViewSet, basename='budget')

urlpatterns = router.urls
