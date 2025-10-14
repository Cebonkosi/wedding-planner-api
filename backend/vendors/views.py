from rest_framework import viewsets, permissions
from .models import VendorCategory, Vendor, BudgetItem
from .serializers import VendorCategorySerializer, VendorSerializer, BudgetItemSerializer

class VendorCategoryViewSet(viewsets.ModelViewSet):
    queryset = VendorCategory.objects.all()
    serializer_class = VendorCategorySerializer
    permission_classes = [permissions.IsAuthenticated]


class VendorViewSet(viewsets.ModelViewSet):
    serializer_class = VendorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Vendor.objects.filter(wedding__owner=self.request.user)


class BudgetItemViewSet(viewsets.ModelViewSet):
    serializer_class = BudgetItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return BudgetItem.objects.filter(wedding__owner=self.request.user)
