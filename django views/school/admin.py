from django.contrib import admin
from .models import Student, Course, Teacher

# Register your models here.

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'created_at']
    search_fields = ['name', 'email']
    list_filter = ['created_at']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'teacher', 'created_at']
    search_fields = ['title', 'teacher__name']
    list_filter = ['teacher', 'created_at']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'course', 'age', 'enrollment_date']
    search_fields = ['name', 'email', 'course__title']
    list_filter = ['course', 'enrollment_date', 'age']
    ordering = ['name']
