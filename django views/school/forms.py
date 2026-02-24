from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    """Form for creating/updating a Student"""
    
    class Meta:
        model = Student
        fields = ['name', 'email', 'course', 'age']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'course': forms.Select(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter age'}),
        }
