# Employee CRUD API - Response Documentation

## API Endpoints Summary

| # | Endpoint | Method | Description |
|---|----------|--------|-------------|
| 1 | `/api/employees/` | POST | Create Employee |
| 2 | `/api/employees/` | GET | Get All Employees |
| 3 | `/api/employees/{id}/` | GET | Get Employee by ID |
| 4 | `/api/employees/{id}/` | PUT | Update Employee (Full Update) |
| 5 | `/api/employees/{id}/` | PATCH | Update Employee (Partial Update) |
| 6 | `/api/employees/{id}/` | DELETE | Delete Employee |

---

## 1. Create Employee - POST

**Endpoint:** `POST /api/employees/`

**Description:** Create a new employee record

### Request Headers
```
Content-Type: application/json
```

### Request Body
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "555-0101",
  "department": "IT",
  "position": "Software Engineer",
  "salary": "75000.00"
}
```

### Response (201 Created)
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

### Error Response (400 Bad Request)
```json
{
  "email": [
    "An employee with this email already exists."
  ]
}
```

---

## 2. Get All Employees - GET

**Endpoint:** `GET /api/employees/`

**Description:** Retrieve all employees with pagination

### Query Parameters
- `page` (optional): Page number for pagination (default: 1)
- `page_size` (optional): Number of results per page (default: 10)

### Response (200 OK)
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
    },
    {
      "id": 2,
      "name": "Jane Smith",
      "email": "jane@example.com",
      "phone": "555-0102",
      "department": "HR",
      "position": "HR Manager",
      "salary": "65000.00",
      "hire_date": "2026-02-12",
      "is_active": true,
      "created_at": "2026-02-12T05:36:18.560460Z",
      "updated_at": "2026-02-12T05:36:18.560478Z"
    },
    {
      "id": 3,
      "name": "Bob Johnson",
      "email": "bob@example.com",
      "phone": "555-0103",
      "department": "FINANCE",
      "position": "Financial Analyst",
      "salary": "60000.00",
      "hire_date": "2026-02-12",
      "is_active": true,
      "created_at": "2026-02-12T05:36:18.565812Z",
      "updated_at": "2026-02-12T05:36:18.565831Z"
    }
  ]
}
```

---

## 3. Get Employee by ID - GET

**Endpoint:** `GET /api/employees/{id}/`

**Description:** Retrieve a specific employee by their ID

### Request
```
GET /api/employees/1/
```

### Response (200 OK)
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

### Error Response (404 Not Found)
```json
{
  "detail": "Not found."
}
```

---

## 4. Update Employee (Full) - PUT

**Endpoint:** `PUT /api/employees/{id}/`

**Description:** Fully update an employee record (all fields must be provided)

### Request Headers
```
Content-Type: application/json
```

### Request Body
```json
{
  "name": "Jane Smith Updated",
  "email": "jane.updated@example.com",
  "phone": "555-0104",
  "department": "SALES",
  "position": "Sales Lead",
  "salary": "70000.00"
}
```

### Response (200 OK)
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

---

## 5. Update Employee (Partial) - PATCH

**Endpoint:** `PATCH /api/employees/{id}/`

**Description:** Partially update an employee record (only provided fields are updated)

### Request Headers
```
Content-Type: application/json
```

### Request Body (example - update only salary and position)
```json
{
  "salary": "65000.00",
  "position": "Senior Financial Analyst"
}
```

### Response (200 OK)
```json
{
  "id": 3,
  "name": "Bob Johnson",
  "email": "bob@example.com",
  "phone": "555-0103",
  "department": "FINANCE",
  "position": "Senior Financial Analyst",
  "salary": "65000.00",
  "hire_date": "2026-02-12",
  "is_active": true,
  "created_at": "2026-02-12T05:36:18.565812Z",
  "updated_at": "2026-02-12T05:36:18.590319Z"
}
```

---

## 6. Delete Employee - DELETE

**Endpoint:** `DELETE /api/employees/{id}/`

**Description:** Delete an employee record

### Request
```
DELETE /api/employees/1/
```

### Response (204 No Content)
```
No content returned. Empty response body.
```

### Error Response (404 Not Found)
```json
{
  "detail": "Not found."
}
```

---

## Field Descriptions

| Field | Type | Description | Required |
|-------|------|-------------|----------|
| id | Integer | Unique employee identifier | No (Auto-generated) |
| name | String | Employee full name | Yes |
| email | String | Employee email address (Unique) | Yes |
| phone | String | Employee phone number | Yes |
| department | String | Department (IT, HR, FINANCE, SALES, OPERATIONS) | Yes |
| position | String | Job position/title | Yes |
| salary | Decimal | Annual salary | Yes |
| hire_date | Date | Date of hire (Auto-set) | No |
| is_active | Boolean | Employee active status | No (Default: true) |
| created_at | DateTime | Record creation timestamp | No (Auto-set) |
| updated_at | DateTime | Last update timestamp | No (Auto-updated) |

---

## Department Options

- `IT` - Information Technology
- `HR` - Human Resources
- `FINANCE` - Finance
- `SALES` - Sales
- `OPERATIONS` - Operations

---

## Status Codes

| Code | Status | Description |
|------|--------|-------------|
| 201 | Created | Employee successfully created |
| 200 | OK | Request successful |
| 204 | No Content | Delete successful |
| 400 | Bad Request | Invalid input data |
| 404 | Not Found | Employee not found |
| 500 | Server Error | Server error occurred |

---

## Validation Rules

1. **Email**: Must be unique, valid email format
2. **Salary**: Must be a positive number
3. **Department**: Must be one of the predefined options
4. **Phone**: String format, up to 15 characters
5. **Name**: Required, up to 100 characters
6. **Position**: Required, up to 100 characters

---

## Example API Usage

### Using curl

```bash
# Create Employee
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

# Get All Employees
curl -X GET http://localhost:8000/api/employees/

# Get Employee by ID
curl -X GET http://localhost:8000/api/employees/1/

# Update Employee (PUT)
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

# Partial Update (PATCH)
curl -X PATCH http://localhost:8000/api/employees/1/ \
  -H "Content-Type: application/json" \
  -d '{"salary": "80000.00"}'

# Delete Employee
curl -X DELETE http://localhost:8000/api/employees/1/
```

### Using Python Requests

```python
import requests

BASE_URL = "http://localhost:8000/api/employees"

# Create
response = requests.post(f"{BASE_URL}/", json={
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "555-0101",
    "department": "IT",
    "position": "Software Engineer",
    "salary": "75000.00"
})

# Get All
response = requests.get(f"{BASE_URL}/")

# Get by ID
response = requests.get(f"{BASE_URL}/1/")

# Update
response = requests.put(f"{BASE_URL}/1/", json={...})

# Partial Update
response = requests.patch(f"{BASE_URL}/1/", json={"salary": "80000.00"})

# Delete
response = requests.delete(f"{BASE_URL}/1/")
```

---

## Notes

- All timestamps are in ISO 8601 format with UTC timezone
- Pagination is applied to GET all employees endpoint (10 results per page)
- Email must be unique across all employees
- Salary values should be positive numbers
- The `hire_date` is automatically set to the current date when an employee is created
- The `updated_at` timestamp is automatically updated whenever changes are made
