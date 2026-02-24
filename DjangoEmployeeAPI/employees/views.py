from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for CRUD operations on Employee model
    
    Provides the following endpoints:
    - POST /api/employees/ - Create Employee
    - GET /api/employees/ - Get All Employees
    - GET /api/employees/{id}/ - Get Employee by ID
    - PUT /api/employees/{id}/ - Update Employee (Full update)
    - PATCH /api/employees/{id}/ - Update Employee (Partial update)
    - DELETE /api/employees/{id}/ - Delete Employee
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    @action(detail=False, methods=['get'])
    def active_employees(self, request):
        """Get all active employees"""
        active_employees = Employee.objects.filter(is_active=True)
        serializer = self.get_serializer(active_employees, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_department(self, request):
        """Get employees filtered by department"""
        department = request.query_params.get('department')
        if not department:
            return Response(
                {'error': 'department query parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        employees = Employee.objects.filter(department=department)
        serializer = self.get_serializer(employees, many=True)
        return Response(serializer.data)

    def create(self, request, *args, **kwargs):
        """Create a new employee"""
        return super().create(request, *args, **kwargs)

    def list(self, request, *args, **kwargs):
        """Get all employees"""
        return super().list(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        """Get employee by ID"""
        return super().retrieve(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        """Update employee (Full update - PUT)"""
        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        """Partially update employee (PATCH)"""
        return super().partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        """Delete employee"""
        return super().destroy(request, *args, **kwargs)

