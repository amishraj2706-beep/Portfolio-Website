from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):
    """
    Serializer for Employee model
    Converts Employee model instances to/from JSON
    """
    class Meta:
        model = Employee
        fields = [
            'id',
            'name',
            'email',
            'phone',
            'department',
            'position',
            'salary',
            'hire_date',
            'is_active',
            'created_at',
            'updated_at'
        ]
        read_only_fields = ['id', 'hire_date', 'created_at', 'updated_at']

    def validate_email(self, value):
        """Validate that email is unique"""
        if Employee.objects.filter(email=value).exists():
            raise serializers.ValidationError("An employee with this email already exists.")
        return value

    def validate_salary(self, value):
        """Validate that salary is positive"""
        if value < 0:
            raise serializers.ValidationError("Salary cannot be negative.")
        return value
