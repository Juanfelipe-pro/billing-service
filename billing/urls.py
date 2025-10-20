from django.urls import path
from billing.views.product_view import ProductListCreateView
from billing.views.supplier_view import SupplierListCreateView
from billing.views.invoice_view import InvoiceCreateView
from billing.views.report_view import SalesReportView

urlpatterns = [
    path("products/", ProductListCreateView.as_view(), name="products"),
    path("suppliers/", SupplierListCreateView.as_view(), name="suppliers"),
    path("invoices/", InvoiceCreateView.as_view(), name="invoices"),
    path("reports/sales/", SalesReportView.as_view(), name="sales-report"),
    path("reports/sales/pdf/", SalesReportView.as_view(), name="sales-report-pdf"),
]
