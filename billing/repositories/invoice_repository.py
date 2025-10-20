from billing.models import Invoice, InvoiceItem

class InvoiceRepository:
    @staticmethod
    def create_invoice(customer_name):
        return Invoice.objects.create(customer_name=customer_name)

    @staticmethod
    def add_item(invoice, product, quantity):
        return InvoiceItem.objects.create(invoice=invoice, product=product, quantity=quantity)

    @staticmethod
    def get_invoice_by_id(pk):
        return Invoice.objects.prefetch_related("items", "items__product").get(id=pk)
