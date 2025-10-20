from django.contrib import admin
from billing.models import Supplier, Product, Invoice, InvoiceItem

admin.site.register(Supplier)
admin.site.register(Product)
admin.site.register(Invoice)
admin.site.register(InvoiceItem)