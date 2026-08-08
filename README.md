# Billing Service

Backend de facturación y control de stock construido con **Django REST Framework**. Arquitectura basada en servicios y repositorios, con signals para control automático de stock y reportes de ventas en JSON y PDF.

## Stack tecnológico

- **Python 3.12+**
- **Django 5.x**
- **Django REST Framework**
- **django-filter** - Filtrado avanzado de queryset
- **ReportLab** - Generación de reportes PDF
- **PostgreSQL** (producción) / **SQLite** (desarrollo)
- **Docker Compose** - Contenedores para DB y app
- **Gunicorn** - Servidor WSGI para producción

## Estructura del proyecto

```
billing-service/
├── billing/                      # Aplicación principal
│   ├── models/
│   │   ├── product.py
│   │   ├── supplier.py
│   │   ├── invoice.py
│   │   └── invoice_item.py
│   ├── views/
│   │   ├── product_view.py
│   │   ├── supplier_view.py
│   │   ├── invoice_view.py
│   │   └── report_view.py
│   ├── services/
│   │   ├── invoice_service.py
│   │   └── report_service.py
│   ├── repositories/
│   │   ├── product_repository.py
│   │   └── invoice_repository.py
│   ├── serializers/
│   │   ├── product_serializer.py
│   │   └── invoice_serializer.py
│   ├── signals/
│   │   └── stock_signals.py
│   ├── utils/
│   │   ├── api_response.py
│   │   └── exceptions.py
│   ├── admin.py
│   ├── apps.py
│   ├── tests.py
│   └── urls.py
├── core/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── manage.py
├── requirements.txt
└── requirements-dev.txt
```

## Arquitectura

El proyecto sigue un patrón de **separación de capas**:

```
Views → Services → Repositories → Models
              ↓
          Signals (stock automático)
```

- **Views**: Manejan HTTP request/response. Delegan toda la lógica a services.
- **Services**: Contienen la lógica de negocio. Usan transacciones atómicas.
- **Repositories**: Abstraen el acceso a datos (queries Django ORM).
- **Models**: Definen esquemas de base de datos y relaciones.
- **Signals**: Reducen stock automáticamente al crear `InvoiceItem`.

### Principios SOLID aplicados

| Principio | Implementación |
|------------|----------------|
| **S – Single Responsibility** | Cada servicio, repositorio y vista tiene una única función |
| **O – Open/Closed** | Fácil de extender con nuevos reportes o servicios |
| **L – Liskov Substitution** | Servicios y repositorios intercambiables |
| **I – Interface Segregation** | Interfaces pequeñas y específicas |
| **D – Dependency Inversion** | Las views dependen de services, no del ORM directamente |

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/api/v1/products/` | Listar productos |
| `POST` | `/api/v1/products/` | Crear producto |
| `GET` | `/api/v1/suppliers/` | Listar proveedores |
| `POST` | `/api/v1/suppliers/` | Crear proveedor |
| `POST` | `/api/v1/invoices/` | Crear factura con items |
| `GET` | `/api/v1/reports/sales/?month=YYYY-MM` | Reporte mensual (JSON) |
| `GET` | `/api/v1/reports/sales/pdf/?month=YYYY-MM` | Reporte mensual (PDF) |

### Ejemplo de respuesta estándar

**Éxito:**
```json
{
  "success": true,
  "data": { "id": 1, "name": "Monitor 27" },
  "message": "Operación exitosa"
}
```

**Error:**
```json
{
  "success": false,
  "error": {
    "code": "STOCK_INSUFFICIENT",
    "message": "Stock insuficiente para Monitor 27",
    "details": []
  }
}
```

### Ejemplo de reporte `/api/v1/reports/sales/?month=2025-10`

```json
{
  "success": true,
  "data": {
    "month": "2025-10",
    "total_sales": 15300000,
    "top_products": [
      {"product_name": "Monitor 27", "qty": 45, "revenue": 6500000},
      {"product_name": "Mouse inalámbrico", "qty": 30, "revenue": 1500000}
    ]
  },
  "message": "Reporte generado exitosamente"
}
```

## Instalación local

### Requisitos

- Python 3.12+
- PostgreSQL (o usa SQLite para desarrollo rápido)
- Docker y Docker Compose (opcional)

### Opción 1: Docker (recomendado)

```bash
git clone https://github.com/Juanfelipe-pro/billing-service.git
cd billing-service

# Crear archivo de variables de entorno
cp .env.example .env
# Editar .env con tus valores de PostgreSQL

# Levantar servicios
docker compose up --build

# Crear migraciones y superusuario
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```

La API estará disponible en `http://localhost:8000/api/v1/`

### Opción 2: Instalación manual

```bash
git clone https://github.com/Juanfelipe-pro/billing-service.git
cd billing-service

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env (para SQLite, cambiar DB_ENGINE a django.db.backends.sqlite3)

# Ejecutar migraciones
python manage.py migrate

# Crear superusuario (opcional)
python manage.py createsuperuser

# Iniciar servidor
python manage.py runserver
```

## Desarrollo

### Instalar dependencias de desarrollo

```bash
pip install -r requirements-dev.txt
```

### Ejecutar tests

```bash
pytest
```

### Formateo y linting

```bash
black .
isort .
flake8 .
```

## Configuración

Las variables de entorno se configuran en el archivo `.env`. Consulta `.env.example` para ver todas las opciones disponibles.

| Variable | Descripción | Default |
|----------|-------------|---------|
| `SECRET_KEY` | Clave secreta de Django | (requerida) |
| `DEBUG` | Modo debug | `False` |
| `ALLOWED_HOSTS` | Hosts permitidos | `localhost,127.0.0.1` |
| `DB_ENGINE` | Motor de base de datos | `django.db.backends.sqlite3` |
| `DB_NAME` | Nombre de la BD | `db.sqlite3` |
| `DB_USER` | Usuario de la BD | (vacío para SQLite) |
| `DB_PASSWORD` | Contraseña de la BD | (vacío para SQLite) |
| `DB_HOST` | Host de la BD | (vacío para SQLite) |
| `DB_PORT` | Puerto de la BD | (vacío para SQLite) |

## Licencia

MIT License
