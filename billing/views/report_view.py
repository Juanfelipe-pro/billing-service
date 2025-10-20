from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from django.http import FileResponse
from billing.services.report_service import ReportService
from billing.utils.api_response import error_response

class SalesReportView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        month = request.query_params.get("month")
        as_pdf = "pdf" in request.path
        if not month:
            return error_response("VALIDATION_ERROR", "Debe especificar el parámetro 'month'")
        result = ReportService.sales_report(month, as_pdf=as_pdf)
        if as_pdf and isinstance(result, bytes):
            return FileResponse(result, as_attachment=True, filename=f"reporte_{month}.pdf", content_type="application/pdf")
        return result
