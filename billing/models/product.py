from django.db import models, F

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    supplier = models.ForeignKey("billing.Supplier", on_delete=models.CASCADE, related_name="products")

    def __str__(self):
        return f"{self.name} ({self.stock})"

    def reduce_stock(self, quantity: int):
        if quantity > self.stock:
            raise ValueError(f"Stock insuficiente para {self.name}")
        self.stock = F("stock") - quantity
        self.save(update_fields=["stock"])
