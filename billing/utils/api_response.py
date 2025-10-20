from rest_framework.response import Response

def success_response(data=None, message="Operación exitosa", status_code=200):
    return Response({"success": True, "data": data, "message": message}, status=status_code)

def error_response(code="ERROR", message="Error", details=None, status_code=400):
    return Response({"success": False, "error": {"code": code, "message": message, "details": details or []}}, status=status_code)
