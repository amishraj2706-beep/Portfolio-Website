from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'department', 'position', 'salary', 'is_active', 'hire_date')
    list_filter = ('department', 'is_active', 'hire_date')
    search_fields = ('name', 'email', 'position')
    readonly_fields = ('id', 'created_at', 'updated_at', 'hire_date')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('id', 'name', 'email', 'phone')
        }),
        ('Employment Information', {
            'fields': ('department', 'position', 'salary', 'hire_date')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

