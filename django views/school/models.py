from django.db import models

# Teacher Model - stores teacher information
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)  # Auto-set when created

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


# Course Model - stores course information
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='courses')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']


# Student Model - stores student information
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')
    age = models.IntegerField()
    enrollment_date = models.DateField(auto_now_add=True)  # Auto-set when created

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
