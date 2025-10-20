from datetime import datetime
from django.db.models import Sum, F
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from billing.models import Invoice, InvoiceItem
from billing.utils.api_response import success_response, error_response

class ReportService:
    @staticmethod
    def sales_report(month_str: str, as_pdf: bool = False):
        try:
            report_date = datetime.strptime(month_str, "%Y-%m")
            year = report_date.year
            month = report_date.month
            invoices = Invoice.objects.filter(date__year=year, date__month=month)
            if not invoices.exists():
                return error_response("NOT_FOUND", "No hay facturas registradas en ese mes.")
            total_sales = invoices.aggregate(total=Sum("total"))["total"] or 0
            top_products = InvoiceItem.objects.filter(invoice__in=invoices).values(product_name=F("product__name")).annotate(qty=Sum("quantity"), revenue=Sum(F("quantity") * F("product__price"))).order_by("-qty")[:10]
            if as_pdf:
                pdf_bytes = ReportService._generate_sales_pdf(month_str, total_sales, top_products)
                return pdf_bytes
            data = {"month": month_str, "total_sales": total_sales, "top_products": list(top_products)}
            return success_response(data, "Reporte generado exitosamente")
        except ValueError:
            return error_response("VALIDATION_ERROR", "Formato de mes inválido. Usa YYYY-MM.")
        except Exception as e:
            return error_response("SERVER_ERROR", str(e))

    @staticmethod
    def _generate_sales_pdf(month_str, total_sales, top_products):
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        elements = []
        title = Paragraph(f"<b>Reporte de Ventas - {month_str}</b>", styles["Title"])
        elements.append(title)
        elements.append(Spacer(1, 12))
        summary = Paragraph(f"<b>Total de ventas:</b> ${total_sales:,.2f}", styles["Normal"])
        elements.append(summary)
        elements.append(Spacer(1, 12))
        data = [["Producto", "Cantidad", "Recaudado"]]
        for p in top_products:
            data.append([p["product_name"], p["qty"], f"${p['revenue']:,.2f}"])
        table = Table(data, colWidths=[8*cm, 3*cm, 4*cm])
        table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey), ("TEXTCOLOR", (0, 0), (-1, 0), colors.black), ("ALIGN", (1, 1), (-1, -1), "CENTER"), ("GRID", (0, 0), (-1, -1), 0.5, colors.grey), ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("BOTTOMPADDING", (0, 0), (-1, 0), 8)]))
        elements.append(table)
        doc.build(elements)
        pdf_value = buffer.getvalue()
        buffer.close()
        return pdf_value
