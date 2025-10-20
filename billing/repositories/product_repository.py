from billing.models import Product

class ProductRepository:
    @staticmethod
    def get_all():
        return Product.objects.all()

    @staticmethod
    def get_by_id(pk):
        return Product.objects.get(pk=pk)

    @staticmethod
    def create(data):
        return Product.objects.create(**data)
