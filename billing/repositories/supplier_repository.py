from billing.models import Supplier

class SupplierRepository:
    @staticmethod
    def get_all():
        return Supplier.objects.all()

    @staticmethod
    def create(data):
        return Supplier.objects.create(**data)
