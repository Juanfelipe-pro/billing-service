from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from billing.repositories.supplier_repository import SupplierRepository
from billing.serializers.supplier_serializer import SupplierSerializer
from billing.utils.api_response import success_response, error_response

class SupplierListCreateView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        suppliers = SupplierRepository.get_all()
        serializer = SupplierSerializer(suppliers, many=True)
        return success_response(serializer.data)

    def post(self, request):
        serializer = SupplierSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data, "Proveedor creado", 201)
        return error_response("VALIDATION_ERROR", "Datos inválidos", serializer.errors)
