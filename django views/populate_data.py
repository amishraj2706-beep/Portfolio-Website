"""
Sample Data Population Script for Django School System

Usage:
    python3 manage.py shell < populate_data.py

Or inside Django shell:
    exec(open('populate_data.py').read())
"""

from school.models import Teacher, Course, Student
from datetime import date, timedelta

# Clear existing data (optional)
# Teacher.objects.all().delete()
# Course.objects.all().delete()
# Student.objects.all().delete()

print("Creating sample data...")
print("=" * 50)

# ==================== CREATE TEACHERS ====================
print("\n📚 Creating Teachers...")

teacher_data = [
    {'name': 'Dr. John Smith', 'email': 'john.smith@school.com', 'phone': '555-0101'},
    {'name': 'Ms. Sarah Johnson', 'email': 'sarah.johnson@school.com', 'phone': '555-0102'},
    {'name': 'Prof. Michael Brown', 'email': 'michael.brown@school.com', 'phone': '555-0103'},
]

teachers = {}
for data in teacher_data:
    try:
        teacher = Teacher.objects.create(**data)
        teachers[data['name']] = teacher
        print(f"  ✓ Created: {teacher.name}")
    except Exception as e:
        print(f"  ✗ Error creating {data['name']}: {e}")

# ==================== CREATE COURSES ====================
print("\n📖 Creating Courses...")

course_data = [
    {
        'title': 'Python Programming',
        'description': 'Learn Python from basics to advanced concepts. Covers data types, functions, OOP, and more.',
        'teacher': teachers.get('Dr. John Smith')
    },
    {
        'title': 'Web Development',
        'description': 'Master HTML, CSS, and JavaScript. Build responsive and interactive websites.',
        'teacher': teachers.get('Ms. Sarah Johnson')
    },
    {
        'title': 'Database Design',
        'description': 'Learn SQL, database normalization, and advanced query optimization.',
        'teacher': teachers.get('Prof. Michael Brown')
    },
    {
        'title': 'Data Science',
        'description': 'Introduction to data analysis, visualization, and machine learning basics.',
        'teacher': teachers.get('Dr. John Smith')
    },
    {
        'title': 'Mobile App Development',
        'description': 'Build mobile applications for iOS and Android using modern frameworks.',
        'teacher': teachers.get('Ms. Sarah Johnson')
    },
]

courses = {}
for data in course_data:
    try:
        course = Course.objects.create(**data)
        courses[data['title']] = course
        print(f"  ✓ Created: {course.title} (by {course.teacher.name})")
    except Exception as e:
        print(f"  ✗ Error creating {data['title']}: {e}")

# ==================== CREATE STUDENTS ====================
print("\n👨‍🎓 Creating Students...")

student_data = [
    {
        'name': 'Alice Wilson',
        'email': 'alice.wilson@student.com',
        'course': courses.get('Python Programming'),
        'age': 21
    },
    {
        'name': 'Bob Martinez',
        'email': 'bob.martinez@student.com',
        'course': courses.get('Web Development'),
        'age': 20
    },
    {
        'name': 'Charlie Lee',
        'email': 'charlie.lee@student.com',
        'course': courses.get('Database Design'),
        'age': 22
    },
    {
        'name': 'Diana Garcia',
        'email': 'diana.garcia@student.com',
        'course': courses.get('Python Programming'),
        'age': 19
    },
    {
        'name': 'Evan Davis',
        'email': 'evan.davis@student.com',
        'course': courses.get('Data Science'),
        'age': 21
    },
    {
        'name': 'Fiona Taylor',
        'email': 'fiona.taylor@student.com',
        'course': courses.get('Web Development'),
        'age': 20
    },
    {
        'name': 'George White',
        'email': 'george.white@student.com',
        'course': courses.get('Mobile App Development'),
        'age': 23
    },
    {
        'name': 'Hannah Rodriguez',
        'email': 'hannah.rodriguez@student.com',
        'course': courses.get('Python Programming'),
        'age': 20
    },
    {
        'name': 'Isaac Anderson',
        'email': 'isaac.anderson@student.com',
        'course': courses.get('Database Design'),
        'age': 22
    },
    {
        'name': 'Julia Thompson',
        'email': 'julia.thompson@student.com',
        'course': courses.get('Data Science'),
        'age': 21
    },
    {
        'name': 'Kevin Jones',
        'email': 'kevin.jones@student.com',
        'course': courses.get('Web Development'),
        'age': 19
    },
    {
        'name': 'Liam Miller',
        'email': 'liam.miller@student.com',
        'course': courses.get('Mobile App Development'),
        'age': 20
    },
    {
        'name': 'Maria Garcia',
        'email': 'maria.garcia@student.com',
        'course': courses.get('Python Programming'),
        'age': 21
    },
    {
        'name': 'Nathan Moore',
        'email': 'nathan.moore@student.com',
        'course': courses.get('Data Science'),
        'age': 22
    },
    {
        'name': 'Olivia Jackson',
        'email': 'olivia.jackson@student.com',
        'course': courses.get('Database Design'),
        'age': 20
    },
]

for data in student_data:
    try:
        student = Student.objects.create(**data)
        print(f"  ✓ Created: {student.name} (Course: {student.course.title})")
    except Exception as e:
        print(f"  ✗ Error creating {data['name']}: {e}")

# ==================== PRINT SUMMARY ====================
print("\n" + "=" * 50)
print("✅ DATA POPULATION COMPLETE!")
print("=" * 50)

print(f"\n📊 Summary:")
print(f"  • Teachers: {Teacher.objects.count()}")
print(f"  • Courses: {Course.objects.count()}")
print(f"  • Students: {Student.objects.count()}")

print(f"\n📚 Courses and Enrollment:")
for course in Course.objects.all():
    student_count = course.students.count()
    print(f"  • {course.title}: {student_count} students")

print(f"\n✨ You can now test the application!")
print("   Visit: http://127.0.0.1:8000/students/")
