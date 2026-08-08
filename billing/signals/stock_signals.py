from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db import transaction
from billing.models import InvoiceItem


@receiver(post_save, sender=InvoiceItem)
def reduce_product_stock(sender, instance, created, **kwargs):
    if created:
        with transaction.atomic():
            product = instance.product
            if instance.quantity > product.stock:
                raise ValueError(f"Stock insuficiente para {product.name}")
            product.stock -= instance.quantity
            product.save(update_fields=["stock"])
            instance.invoice.update_total()
