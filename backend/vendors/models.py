from django.db import models
from backend.weddings.models import Wedding

class VendorCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Vendor(models.Model):
    wedding = models.ForeignKey(Wedding, on_delete=models.CASCADE, related_name='vendors')
    category = models.ForeignKey(VendorCategory, on_delete=models.SET_NULL, null=True, related_name='vendors')
    name = models.CharField(max_length=150)
    contact_info = models.CharField(max_length=150, blank=True)
    cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.name} - {self.category}"


class BudgetItem(models.Model):
    wedding = models.ForeignKey(Wedding, on_delete=models.CASCADE, related_name='budget_items')
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='budget_items')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.vendor.name} - {self.amount}"
