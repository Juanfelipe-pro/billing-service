class BillingError(Exception):
    pass

class StockInsufficientError(BillingError):
    pass

class ValidationError(BillingError):
    pass

class NotFoundError(BillingError):
    pass
