# Django Employee CRUD REST API

A complete CRUD (Create, Read, Update, Delete) REST API built with Django and Django REST Framework for managing employee records.

## 📋 Features

- ✅ **Create Employee** - POST `/api/employees/`
- ✅ **Get All Employees** - GET `/api/employees/`
- ✅ **Get Employee by ID** - GET `/api/employees/{id}/`
- ✅ **Update Employee (Full)** - PUT `/api/employees/{id}/`
- ✅ **Update Employee (Partial)** - PATCH `/api/employees/{id}/`
- ✅ **Delete Employee** - DELETE `/api/employees/{id}/`

## 🛠️ Tech Stack

- **Framework:** Django 4.2.8
- **API Framework:** Django REST Framework 3.14.0
- **Database:** SQLite (default)
- **Python:** 3.9+
- **Additional:** python-decouple 3.8

## 📦 Project Structure

```
DjangoEmployeeAPI/
├── employee_project/          # Main Django project
│   ├── settings.py           # Project settings
│   ├── urls.py               # Project URLs
│   ├── wsgi.py               # WSGI configuration
│   └── asgi.py               # ASGI configuration
├── employees/                 # Employee app
│   ├── models.py             # Employee model definition
│   ├── views.py              # ViewSet for CRUD operations
│   ├── serializers.py        # Employee serializer
│   ├── urls.py               # App URLs
│   ├── admin.py              # Admin configuration
│   ├── apps.py               # App configuration
│   └── migrations/           # Database migrations
├── manage.py                 # Django management script
├── db.sqlite3                # SQLite database
├── test_api.py               # API test script
├── Employee_CRUD_API.postman_collection.json  # Postman collection
├── API_RESPONSES.md          # API documentation
└── README.md                 # This file
```

## 🚀 Installation & Setup

### 1. Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### 2. Create Virtual Environment

```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install Django==4.2.8
pip install djangorestframework==3.14.0
pip install python-decouple==3.8
```

Or install from requirements file:

```bash
pip install -r requirements.txt
```

### 4. Database Migration

```bash
cd DjangoEmployeeAPI
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional - for Admin Panel)

```bash
python manage.py createsuperuser
```

Follow the prompts to create a superuser account.

### 6. Run Development Server

```bash
python manage.py runserver 8000
```

The API will be available at: `http://localhost:8000/`

### 7. Access Admin Panel (Optional)

Navigate to `http://localhost:8000/admin/` and log in with your superuser credentials.

---

## 📡 API Endpoints

### Base URL
```
http://localhost:8000/api/employees/
```

### 1. Create Employee (POST)

**Endpoint:** `POST /api/employees/`

```bash
curl -X POST http://localhost:8000/api/employees/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "555-0101",
    "department": "IT",
    "position": "Software Engineer",
    "salary": "75000.00"
  }'
```

**Response (201 Created):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "555-0101",
  "department": "IT",
  "position": "Software Engineer",
  "salary": "75000.00",
  "hire_date": "2026-02-12",
  "is_active": true,
  "created_at": "2026-02-12T05:36:18.554742Z",
  "updated_at": "2026-02-12T05:36:18.554764Z"
}
```

### 2. Get All Employees (GET)

**Endpoint:** `GET /api/employees/`

```bash
curl -X GET http://localhost:8000/api/employees/
```

**Response (200 OK):**
```json
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "phone": "555-0101",
      "department": "IT",
      "position": "Software Engineer",
      "salary": "75000.00",
      "hire_date": "2026-02-12",
      "is_active": true,
      "created_at": "2026-02-12T05:36:18.554742Z",
      "updated_at": "2026-02-12T05:36:18.554764Z"
    }
  ]
}
```

### 3. Get Employee by ID (GET)

**Endpoint:** `GET /api/employees/{id}/`

```bash
curl -X GET http://localhost:8000/api/employees/1/
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "555-0101",
  "department": "IT",
  "position": "Software Engineer",
  "salary": "75000.00",
  "hire_date": "2026-02-12",
  "is_active": true,
  "created_at": "2026-02-12T05:36:18.554742Z",
  "updated_at": "2026-02-12T05:36:18.554764Z"
}
```

### 4. Update Employee (PUT - Full Update)

**Endpoint:** `PUT /api/employees/{id}/`

```bash
curl -X PUT http://localhost:8000/api/employees/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Jane Smith Updated",
    "email": "jane.updated@example.com",
    "phone": "555-0104",
    "department": "SALES",
    "position": "Sales Lead",
    "salary": "70000.00"
  }'
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "Jane Smith Updated",
  "email": "jane.updated@example.com",
  "phone": "555-0104",
  "department": "SALES",
  "position": "Sales Lead",
  "salary": "70000.00",
  "hire_date": "2026-02-12",
  "is_active": true,
  "created_at": "2026-02-12T05:36:18.554742Z",
  "updated_at": "2026-02-12T05:36:18.583452Z"
}
```

### 5. Partial Update Employee (PATCH)

**Endpoint:** `PATCH /api/employees/{id}/`

```bash
curl -X PATCH http://localhost:8000/api/employees/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "salary": "65000.00",
    "position": "Senior Financial Analyst"
  }'
```

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "555-0101",
  "department": "IT",
  "position": "Senior Financial Analyst",
  "salary": "65000.00",
  "hire_date": "2026-02-12",
  "is_active": true,
  "created_at": "2026-02-12T05:36:18.554742Z",
  "updated_at": "2026-02-12T05:36:18.590319Z"
}
```

### 6. Delete Employee (DELETE)

**Endpoint:** `DELETE /api/employees/{id}/`

```bash
curl -X DELETE http://localhost:8000/api/employees/1/
```

**Response (204 No Content):**
```
Empty response body
```

---

## 📊 Field Specifications

| Field | Type | Description | Required |
|-------|------|-------------|----------|
| id | Integer | Unique employee ID | Auto-generated |
| name | String | Employee full name | Yes |
| email | String | Employee email (Unique) | Yes |
| phone | String | Employee phone number | Yes |
| department | String | Department assigned | Yes |
| position | String | Job title/position | Yes |
| salary | Decimal | Annual salary | Yes |
| hire_date | Date | Date of hire | Auto-set |
| is_active | Boolean | Active status | Default: true |
| created_at | DateTime | Creation timestamp | Auto-set |
| updated_at | DateTime | Last update timestamp | Auto-updated |

### Department Options

- `IT` - Information Technology
- `HR` - Human Resources
- `FINANCE` - Finance
- `SALES` - Sales
- `OPERATIONS` - Operations

---

## 🧪 Testing the API

### Using Postman

1. Open Postman
2. Import the collection: `Employee_CRUD_API.postman_collection.json`
3. Update the base URL if running on a different port
4. Execute each request to test the endpoints

### Using the Test Script

```bash
python test_api.py
```

This will run a comprehensive test suite covering all CRUD operations.

### Using Python Requests

```python
import requests

BASE_URL = "http://localhost:8000/api/employees"

# Create Employee
response = requests.post(f"{BASE_URL}/", json={
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "555-0101",
    "department": "IT",
    "position": "Software Engineer",
    "salary": "75000.00"
})
print(response.json())

# Get All Employees
response = requests.get(f"{BASE_URL}/")
print(response.json())

# Get Employee by ID
response = requests.get(f"{BASE_URL}/1/")
print(response.json())

# Update Employee (PUT)
response = requests.put(f"{BASE_URL}/1/", json={
    "name": "Jane Smith",
    "email": "jane@example.com",
    "phone": "555-0102",
    "department": "HR",
    "position": "HR Manager",
    "salary": "65000.00"
})
print(response.json())

# Partial Update (PATCH)
response = requests.patch(f"{BASE_URL}/1/", json={
    "salary": "80000.00"
})
print(response.json())

# Delete Employee
response = requests.delete(f"{BASE_URL}/1/")
print(response.status_code)
```

---

## 🔍 Model Details

### Employee Model Fields

```python
class Employee(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    position = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    hire_date = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

---

## ✅ Validation Rules

1. **Email**: Must be unique and valid email format
2. **Salary**: Must be a positive number
3. **Phone**: String format, up to 15 characters
4. **Name**: Required, up to 100 characters
5. **Position**: Required, up to 100 characters
6. **Department**: Must be one of the predefined options

---

## 📝 Serializer Details

The `EmployeeSerializer` includes:

- Custom email validation (ensures uniqueness)
- Salary validation (must be positive)
- Read-only fields: `id`, `hire_date`, `created_at`, `updated_at`
- Automatic datetime handling

---

## 🔧 Configuration

### settings.py

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'employees',
]

REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
    'DEFAULT_FILTER_BACKENDS': [
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter'
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny'
    ]
}
```

---

## 📚 Documentation

- **API Documentation:** See `API_RESPONSES.md` for detailed endpoint documentation
- **Postman Collection:** Import `Employee_CRUD_API.postman_collection.json` for ready-to-use API requests

---

## 🚨 Error Handling

All errors follow standard HTTP status codes:

| Status Code | Meaning |
|-------------|---------|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 404 | Not Found |
| 500 | Internal Server Error |

---

## 🎯 Future Enhancements

- [ ] Add filtering by department
- [ ] Add search functionality
- [ ] Add authentication/authorization
- [ ] Add rate limiting
- [ ] Add API versioning
- [ ] Add comprehensive logging
- [ ] Add email validation with verification
- [ ] Add performance monitoring

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Developer

Created as a demonstration of Django REST Framework capabilities for building robust CRUD APIs.

---

## 📞 Support

For issues or questions, please refer to the API response documentation or test the endpoints using the provided Postman collection.

---

## 🎓 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework Documentation](https://www.django-rest-framework.org/)
- [API Best Practices](https://restfulapi.net/)
- [HTTP Status Codes](https://httpwg.org/specs/rfc7231.html#status.codes)

---

**Last Updated:** February 12, 2026
**Version:** 1.0.0
