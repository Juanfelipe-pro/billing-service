from django.db import models, transaction
from django.db.models import Sum, F

class Invoice(models.Model):
    date = models.DateField(auto_now_add=True)
    customer_name = models.CharField(max_length=100)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"Factura #{self.id} - {self.customer_name}"

    @transaction.atomic
    def update_total(self):
        total = self.items.aggregate(total=Sum(F("quantity") * F("product__price")))["total"] or 0
        self.total = total
        self.save(update_fields=["total"])
        return total
