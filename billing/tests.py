from django.test import TestCase
from decimal import Decimal
from billing.models import Supplier, Product, Invoice, InvoiceItem


class SupplierModelTest(TestCase):
    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="Proveedor Test",
            contact_email="test@proveedor.com",
            phone="3001234567",
        )

    def test_str(self):
        self.assertEqual(str(self.supplier), "Proveedor Test")

    def test_create_supplier(self):
        self.assertEqual(Supplier.objects.count(), 1)
        self.assertEqual(self.supplier.name, "Proveedor Test")


class ProductModelTest(TestCase):
    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="Proveedor", contact_email="prov@test.com"
        )
        self.product = Product.objects.create(
            name="Monitor 27",
            price=Decimal("1500000.00"),
            stock=10,
            supplier=self.supplier,
        )

    def test_str(self):
        self.assertEqual(str(self.product), "Monitor 27 (10)")

    def test_initial_stock(self):
        self.assertEqual(self.product.stock, 10)


class InvoiceModelTest(TestCase):
    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="Proveedor", contact_email="prov@test.com"
        )
        self.product = Product.objects.create(
            name="Mouse", price=Decimal("50000.00"), stock=20, supplier=self.supplier
        )
        self.invoice = Invoice.objects.create(customer_name="Cliente Test")

    def test_str(self):
        self.assertIn("Cliente Test", str(self.invoice))

    def test_initial_total(self):
        self.assertEqual(self.invoice.total, Decimal("0"))


class InvoiceItemModelTest(TestCase):
    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="Proveedor", contact_email="prov@test.com"
        )
        self.product = Product.objects.create(
            name="Teclado", price=Decimal("80000.00"), stock=15, supplier=self.supplier
        )
        self.invoice = Invoice.objects.create(customer_name="Cliente")
        self.item = InvoiceItem.objects.create(
            invoice=self.invoice, product=self.product, quantity=3
        )

    def test_subtotal_calculation(self):
        self.assertEqual(self.item.subtotal, Decimal("240000.00"))

    def test_str(self):
        self.assertEqual(str(self.item), "Teclado x3")
