from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from billing.repositories.product_repository import ProductRepository
from billing.serializers.product_serializer import ProductSerializer
from billing.utils.api_response import success_response, error_response

class ProductListCreateView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        products = ProductRepository.get_all()
        serializer = ProductSerializer(products, many=True)
        return success_response(serializer.data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return success_response(serializer.data, "Producto creado", 201)
        return error_response("VALIDATION_ERROR", "Datos inválidos", serializer.errors)
