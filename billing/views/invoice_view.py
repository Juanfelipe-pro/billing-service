from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from billing.services.invoice_service import InvoiceService

class InvoiceCreateView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        return InvoiceService.create_invoice(request.data)
