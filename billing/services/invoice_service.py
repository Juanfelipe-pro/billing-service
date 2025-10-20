from django.db import transaction
from billing.models import Product
from billing.repositories.invoice_repository import InvoiceRepository
from billing.utils.api_response import success_response, error_response

class InvoiceService:
    @staticmethod
    @transaction.atomic
    def create_invoice(data):
        try:
            customer_name = data.get("customer_name")
            items = data.get("items", [])
            if not items:
                return error_response("VALIDATION_ERROR", "Debe incluir al menos un producto en la factura")
            invoice = InvoiceRepository.create_invoice(customer_name)
            for item in items:
                product = Product.objects.get(id=item["product_id"])
                if product.stock < item["quantity"]:
                    raise ValueError(f"Stock insuficiente para {product.name}")
                InvoiceRepository.add_item(invoice, product, item["quantity"])
            invoice.update_total()
            return success_response({"invoice_id": invoice.id, "customer_name": invoice.customer_name, "total": invoice.total}, "Factura creada correctamente", 201)
        except Product.DoesNotExist:
            return error_response("NOT_FOUND", "Producto no encontrado")
        except ValueError as e:
            transaction.set_rollback(True)
            return error_response("STOCK_INSUFFICIENT", str(e))
        except Exception as e:
            transaction.set_rollback(True)
            return error_response("SERVER_ERROR", str(e))
