import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000/api/employees"

# Color codes for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
RESET = '\033[0m'
BLUE = '\033[94m'

def test_create_employee(name, email, phone, department, position, salary):
    """Test CREATE - POST request"""
    print(f"\n{BLUE}Testing CREATE Employee{RESET}")
    data = {
        "name": name,
        "email": email,
        "phone": phone,
        "department": department,
        "position": position,
        "salary": salary
    }
    response = requests.post(f"{BASE_URL}/", json=data)
    if response.status_code == 201:
        print(f"{GREEN}✓ CREATE Success (Status: 201){RESET}")
        return response.json()
    else:
        print(f"{RED}✗ CREATE Failed (Status: {response.status_code}){RESET}")
        print(f"Response: {response.text}")
        return None

def test_get_all_employees():
    """Test READ - GET all employees"""
    print(f"\n{BLUE}Testing GET All Employees{RESET}")
    response = requests.get(f"{BASE_URL}/")
    if response.status_code == 200:
        print(f"{GREEN}✓ GET All Success (Status: 200){RESET}")
        return response.json()
    else:
        print(f"{RED}✗ GET All Failed (Status: {response.status_code}){RESET}")
        return None

def test_get_employee_by_id(employee_id):
    """Test READ - GET employee by ID"""
    print(f"\n{BLUE}Testing GET Employee by ID: {employee_id}{RESET}")
    response = requests.get(f"{BASE_URL}/{employee_id}/")
    if response.status_code == 200:
        print(f"{GREEN}✓ GET by ID Success (Status: 200){RESET}")
        return response.json()
    else:
        print(f"{RED}✗ GET by ID Failed (Status: {response.status_code}){RESET}")
        return None

def test_update_employee_full(employee_id, name, email, phone, department, position, salary):
    """Test UPDATE - PUT (Full update)"""
    print(f"\n{BLUE}Testing UPDATE Employee (PUT): {employee_id}{RESET}")
    data = {
        "name": name,
        "email": email,
        "phone": phone,
        "department": department,
        "position": position,
        "salary": salary
    }
    response = requests.put(f"{BASE_URL}/{employee_id}/", json=data)
    if response.status_code == 200:
        print(f"{GREEN}✓ UPDATE (PUT) Success (Status: 200){RESET}")
        return response.json()
    else:
        print(f"{RED}✗ UPDATE (PUT) Failed (Status: {response.status_code}){RESET}")
        print(f"Response: {response.text}")
        return None

def test_partial_update_employee(employee_id, update_data):
    """Test UPDATE - PATCH (Partial update)"""
    print(f"\n{BLUE}Testing PARTIAL UPDATE Employee (PATCH): {employee_id}{RESET}")
    response = requests.patch(f"{BASE_URL}/{employee_id}/", json=update_data)
    if response.status_code == 200:
        print(f"{GREEN}✓ UPDATE (PATCH) Success (Status: 200){RESET}")
        return response.json()
    else:
        print(f"{RED}✗ UPDATE (PATCH) Failed (Status: {response.status_code}){RESET}")
        print(f"Response: {response.text}")
        return None

def test_delete_employee(employee_id):
    """Test DELETE"""
    print(f"\n{BLUE}Testing DELETE Employee: {employee_id}{RESET}")
    response = requests.delete(f"{BASE_URL}/{employee_id}/")
    if response.status_code == 204:
        print(f"{GREEN}✓ DELETE Success (Status: 204){RESET}")
        return True
    else:
        print(f"{RED}✗ DELETE Failed (Status: {response.status_code}){RESET}")
        print(f"Response: {response.text}")
        return False

def print_response(title, data):
    """Print formatted response"""
    print(f"\n{YELLOW}Response Data:{RESET}")
    print(json.dumps(data, indent=2, default=str))

# Run tests
print(f"\n{YELLOW}{'='*60}{RESET}")
print(f"{YELLOW}DJANGO EMPLOYEE CRUD API - TEST SUITE{RESET}")
print(f"{YELLOW}{'='*60}{RESET}")

# 1. Create multiple employees
employee1 = test_create_employee(
    "John Doe",
    "john@example.com",
    "555-0101",
    "IT",
    "Software Engineer",
    "75000.00"
)
if employee1:
    print_response("Employee 1", employee1)
    emp1_id = employee1['id']

employee2 = test_create_employee(
    "Jane Smith",
    "jane@example.com",
    "555-0102",
    "HR",
    "HR Manager",
    "65000.00"
)
if employee2:
    print_response("Employee 2", employee2)
    emp2_id = employee2['id']

employee3 = test_create_employee(
    "Bob Johnson",
    "bob@example.com",
    "555-0103",
    "FINANCE",
    "Financial Analyst",
    "60000.00"
)
if employee3:
    print_response("Employee 3", employee3)
    emp3_id = employee3['id']

# 2. Get all employees
all_employees = test_get_all_employees()
if all_employees:
    print_response("All Employees", all_employees)

# 3. Get employee by ID
employee_detail = test_get_employee_by_id(emp1_id)
if employee_detail:
    print_response("Employee by ID", employee_detail)

# 4. Update employee (PUT - Full update)
updated = test_update_employee_full(
    emp2_id,
    "Jane Smith Updated",
    "jane.updated@example.com",
    "555-0104",
    "SALES",
    "Sales Lead",
    "70000.00"
)
if updated:
    print_response("Updated Employee (PUT)", updated)

# 5. Partial update employee (PATCH)
partial_updated = test_partial_update_employee(
    emp3_id,
    {"salary": "65000.00", "position": "Senior Financial Analyst"}
)
if partial_updated:
    print_response("Partial Updated Employee (PATCH)", partial_updated)

# 6. Get all employees again to verify updates
all_employees_updated = test_get_all_employees()
if all_employees_updated:
    print_response("All Employees After Updates", all_employees_updated)

# 7. Delete employee
deleted = test_delete_employee(emp2_id)

# 8. Get all employees after deletion
all_employees_final = test_get_all_employees()
if all_employees_final:
    print_response("All Employees After Deletion", all_employees_final)

print(f"\n{YELLOW}{'='*60}{RESET}")
print(f"{YELLOW}TEST SUITE COMPLETED{RESET}")
print(f"{YELLOW}{'='*60}{RESET}\n")
