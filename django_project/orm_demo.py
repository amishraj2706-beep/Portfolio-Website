"""
Django ORM Demo - Complete CRUD Operations Example
This script demonstrates all basic Django ORM operations
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from main.models import Course, Student

print("=" * 60)
print("DJANGO ORM DEMO - CRUD OPERATIONS")
print("=" * 60)

# ────────────────── CREATE ────────────────────
print("\n📝 CREATE - Adding data to database")
print("-" * 60)

# Delete existing data for fresh start
Course.objects.all().delete()
Student.objects.all().delete()

c1 = Course.objects.create(title="Python")
c2 = Course.objects.create(title="Django")
print(f"✓ Created courses: {c1.title}, {c2.title}")

s1 = Student.objects.create(name="John", age=22, course=c1, email="john@example.com")
s2 = Student.objects.create(name="Sara", age=19, course=c1, email="sara@example.com")
s3 = Student.objects.create(name="Ali", age=25, course=c2, email="ali@example.com")
print(f"✓ Created students: {s1.name}, {s2.name}, {s3.name}")

# ────────────────── READ (Basic) ────────────────────
print("\n📖 READ - Retrieving data from database")
print("-" * 60)

all_students = Student.objects.all()
print(f"All students: {list(all_students.values_list('name', flat=True))}")

age_22 = Student.objects.filter(age=22)
print(f"Students age 22: {list(age_22.values_list('name', flat=True))}")

first_student = Student.objects.get(id=1)
print(f"Student with id=1: {first_student.name}")

total_count = Student.objects.count()
print(f"Total students: {total_count}")

first_rec = Student.objects.first()
print(f"First record: {first_rec.name}")

last_rec = Student.objects.last()
print(f"Last record: {last_rec.name}")

# ────────────────── READ (Advanced Filters) ────────────────────
print("\n🔍 FILTER LOOKUPS - Advanced queries")
print("-" * 60)

# Greater than
older = Student.objects.filter(age__gt=20)
print(f"Students older than 20: {list(older.values_list('name', flat=True))}")

# Less than
younger = Student.objects.filter(age__lt=22)
print(f"Students younger than 22: {list(younger.values_list('name', flat=True))}")

# Greater than or equal
age_gte = Student.objects.filter(age__gte=22)
print(f"Students age >= 22: {list(age_gte.values_list('name', flat=True))}")

# Contains (case-sensitive)
name_contains = Student.objects.filter(name__contains='a')
print(f"Names containing 'a': {list(name_contains.values_list('name', flat=True))}")

# Starts with
starts_with = Student.objects.filter(name__startswith='J')
print(f"Names starting with 'J': {list(starts_with.values_list('name', flat=True))}")

# In a list
in_list = Student.objects.filter(age__in=[19, 25])
print(f"Students age 19 or 25: {list(in_list.values_list('name', flat=True))}")

# Related lookup (course)
python_students = Student.objects.filter(course__title="Python")
print(f"Students in Python course: {list(python_students.values_list('name', flat=True))}")

# ────────────────── UPDATE ────────────────────
print("\n✏️  UPDATE - Modifying data")
print("-" * 60)

student = Student.objects.get(name="John")
print(f"Before: {student.name}, age={student.age}")
student.age = 23
student.save()
print(f"After: {student.name}, age={student.age}")

# Bulk update using update()
Student.objects.filter(course__title="Python").update(age=20)
print(f"Updated all Python students age to 20")

# ────────────────── DELETE ────────────────────
print("\n🗑️  DELETE - Removing data")
print("-" * 60)

print(f"Students before delete: {Student.objects.count()}")
Student.objects.filter(age__lt=20).delete()
print(f"Deleted students with age < 20")
print(f"Students after delete: {Student.objects.count()}")

# ────────────────── AGGREGATION ────────────────────
print("\n📊 AGGREGATION - Statistical queries")
print("-" * 60)

from django.db.models import Count, Avg, Max, Min

# Count students per course
courses_with_count = Course.objects.annotate(student_count=Count('students'))
for course in courses_with_count:
    print(f"Course '{course.title}': {course.student_count} students")

# Get average age
avg_age = Student.objects.aggregate(Avg('age'))
print(f"Average age: {avg_age['age__avg']:.1f}")

# Max and Min age
max_age = Student.objects.aggregate(Max('age'))
min_age = Student.objects.aggregate(Min('age'))
print(f"Age range: {min_age['age__min']} - {max_age['age__max']}")

# ────────────────── ORDERING ────────────────────
print("\n📋 ORDERING - Sorting results")
print("-" * 60)

ascending = Student.objects.order_by('age').values_list('name', 'age')
print(f"Students by age (ascending): {list(ascending)}")

descending = Student.objects.order_by('-age').values_list('name', 'age')
print(f"Students by age (descending): {list(descending)}")

# ────────────────── SLICING ────────────────────
print("\n✂️  SLICING - Limiting results")
print("-" * 60)

first_two = Student.objects.all()[:2]
print(f"First 2 students: {list(first_two.values_list('name', flat=True))}")

middle = Student.objects.all()[1:3]
print(f"Students from index 1-3: {list(middle.values_list('name', flat=True))}")

# ────────────────── VALUES & VALUES_LIST ────────────────────
print("\n📦 VALUES & VALUES_LIST - Getting specific fields")
print("-" * 60)

# Values returns dictionaries
values_result = Student.objects.values('name', 'age')
print(f"As dictionaries: {list(values_result)}")

# Values_list returns tuples
list_result = Student.objects.values_list('name', 'age')
print(f"As tuples: {list(list_result)}")

# Flat list with single field
flat_result = Student.objects.values_list('name', flat=True)
print(f"Flat list: {list(flat_result)}")

# ────────────────── EXISTS & COUNT ────────────────────
print("\n❓ EXISTS vs COUNT - Checking for records")
print("-" * 60)

has_python = Student.objects.filter(course__title="Python").exists()
print(f"Python course has students: {has_python}")

count = Student.objects.filter(course__title="Django").count()
print(f"Django course student count: {count}")

print("\n" + "=" * 60)
print("✅ DEMO COMPLETED SUCCESSFULLY!")
print("=" * 60)
