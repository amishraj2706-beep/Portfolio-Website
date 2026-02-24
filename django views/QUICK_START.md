# 🚀 Quick Start Guide

## Setup Instructions

### 1️⃣ Start the Server
```bash
cd /Users/amish/Desktop/VS-code-Codes/"django views"
python3 manage.py runserver
```

### 2️⃣ Access the Application
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
  - Username: `admin`
  - Password: `admin123`

---

## 📍 Available URLs

### Student Views (Function-Based)
| URL | Description |
|-----|-------------|
| `/students/` | List all students with filtering, ordering & pagination |
| `/students/1/` | View single student details |
| `/students/add/` | Add a new student (form) |

**Query Parameters for `/students/`:**
- `?course=1` - Filter by course
- `?order=name` or `?order=-name` - Sort by name
- `?order=age` or `?order=-age` - Sort by age  
- `?page=2` - Go to page 2

**Example:** `/students/?course=1&order=-age&page=1`

---

### Course Views (Class-Based)
| URL | Description |
|-----|-------------|
| `/courses/` | List all courses with filtering & pagination |
| `/courses/1/` | View single course details and enrolled students |

**Query Parameters for `/courses/`:**
- `?teacher=John` - Filter by teacher name (searches)
- `?order=title` or `?order=-title` - Sort by title
- `?page=2` - Go to page 2

**Example:** `/courses/?teacher=John&order=-title`

---

## 🏗️ What We Built

### ✅ Models (3)
- **Teacher**: Name, Email, Phone
- **Course**: Title, Description, Teacher (FK)
- **Student**: Name, Email, Course (FK), Age

### ✅ Views (5)
- **FBV - Student List** (with filtering, ordering, pagination)
- **FBV - Student Detail** (single student)
- **FBV - Add Student** (form with GET & POST)
- **CBV - Course List** (with filtering, ordering, pagination)
- **CBV - Course Detail** (with enrolled students)

### ✅ Forms (1)
- **StudentForm**: For adding/editing students

### ✅ Features (3)
- **Filtering**: By course/teacher
- **Ordering**: By name, age, date, or title
- **Pagination**: 5 records per page

---

## 💡 Side-by-Side Comparison: FBV vs CBV

### Function-Based View (Student List)
```python
# More control, more code
def student_list(request):
    students = Student.objects.all()
    
    # Manual filtering
    course_id = request.GET.get('course')
    if course_id:
        students = students.filter(course_id=course_id)
    
    # Manual pagination
    paginator = Paginator(students, 5)
    page_obj = paginator.get_page(request.GET.get('page'))
    
    return render(request, 'student_list.html', {...})
```

### Class-Based View (Course List)
```python
# Less code, more automatic
class CourseListView(ListView):
    model = Course
    paginate_by = 5  # Automatic!
    
    def get_queryset(self):
        queryset = Course.objects.all()
        # Just return the filtered queryset
        return queryset
```

**When to use:**
- **FBV**: Simple views, need full control
- **CBV**: Standard operations (list, detail, create, update)

---

## 🔄 GET vs POST Example

In `add_student()` view:

```python
if request.method == 'POST':           # Form submitted
    form = StudentForm(request.POST)
    if form.is_valid():                # Data is correct
        form.save()                    # Save to database
        return redirect('student_list')
else:                                  # First visit
    form = StudentForm()               # Empty form

return render(request, 'add_student.html', {'form': form})
```

**User Journey:**
1. User visits `/students/add/` → GET request → Empty form
2. User fills form and clicks Submit → POST request → Validate
3. If valid → Save and redirect → List view
4. If invalid → Show form with errors

---

## 📊 Database Relationships

```
Teacher (1)     ───────────────────────  (Many) Course
  • id                                      • id
  • name                                    • title
  • email                          ├───────• teacher_id (FK)
  • phone                                   • description

                    Course (1)     ───────────────────  (Many) Student
                                                           • id
                                                           • name
                                                           • email
                                                    ├───────• course_id (FK)
                                                           • age
```

**Access Related Data:**
```python
# From teacher to courses
teacher = Teacher.objects.get(id=1)
teacher.courses.all()  # All courses by this teacher

# From course to students
course = Course.objects.get(id=1)
course.students.all()  # All students in this course

# From student to course & teacher
student = Student.objects.get(id=1)
student.course.title   # Course title
student.course.teacher.name  # Teacher name
```

---

## 🎯 Common Django Commands

```bash
# Create new app
python3 manage.py startapp appname

# Create migrations (after model changes)
python3 manage.py makemigrations

# Apply migrations (update database)
python3 manage.py migrate

# Create superuser
python3 manage.py createsuperuser

# Run development server
python3 manage.py runserver

# Run tests
python3 manage.py test

# Open Python shell with Django
python3 manage.py shell
```

---

## 🎨 Template Tags Used

```django
{# Display variables #}
{{ variable_name }}

{# Loops #}
{% for item in items %}
    {{ item.name }}
{% empty %}
    No items
{% endfor %}

{# Conditionals #}
{% if user.is_authenticated %}
    Welcome {{ user.name }}
{% else %}
    Please login
{% endif %}

{# URL generation #}
<a href="{% url 'student_detail' student.id %}">View</a>

{# Date formatting #}
{{ created_at|date:"M d, Y" }}

{# Truncate text #}
{{ text|truncatewords:20 }}

{# CSRF token (required in forms) #}
{% csrf_token %}
```

---

## ❌ Common Errors & Fixes

### Error: `NameError: name 'request' is not defined`
**Fix:** Make sure view function has `request` parameter
```python
# Wrong
def my_view():
    return render(...)

# Correct
def my_view(request):
    return render(request, ...)
```

### Error: `NoReverseMatch: 'student_detail' is not a registered namespace`
**Fix:** Make sure URL pattern has a `name` parameter
```python
# school/urls.py
path('students/<int:pk>/', views.student_detail, name='student_detail')
```

### Error: Template not found
**Fix:** Create `templates/` folder in app directory
```
school/
└── templates/
    ├── base.html
    ├── student_list.html
    └── ...
```

### Error: `django.core.exceptions.FieldDoesNotExist`
**Fix:** Make sure you're using correct field names
```python
# Make sure the field exists in the model
Student.objects.filter(course_id=1)  # ✓ Correct
Student.objects.filter(course=1)     # ✗ Wrong
```

---

## 🧪 Testing Checklist

- [ ] Can view student list
- [ ] Filtering by course works
- [ ] Ordering by name/age works
- [ ] Pagination shows 5 items per page
- [ ] Can view single student
- [ ] Can add new student via form
- [ ] Form validation works (try invalid email)
- [ ] Can view course list
- [ ] Can view course detail with students
- [ ] Admin panel works (add data there)

---

## 📁 Files Created

```
school/
├── admin.py                          # Model registration
├── apps.py                           # App configuration
├── forms.py                          # StudentForm ⭐
├── models.py                         # Teacher, Course, Student ⭐
├── tests.py                          # Test cases (optional)
├── views.py                          # All 5 views ⭐
├── urls.py                           # URL routing ⭐
├── migrations/
│   ├── 0001_initial.py              # Initial model creation
│   └── __init__.py
└── templates/
    ├── base.html                    # Base template ⭐
    ├── student_list.html            # Student list ⭐
    ├── student_detail.html          # Student detail ⭐
    ├── add_student.html             # Add student form ⭐
    ├── course_list.html             # Course list ⭐
    └── course_detail.html           # Course detail ⭐
```

---

## 🔐 Admin Credentials
- **URL**: http://127.0.0.1:8000/admin/
- **Username**: `admin`
- **Password**: `admin123`

---

**Next Steps:**
1. Add sample data via admin
2. Test all features in the UI
3. Study [COMPLETE_GUIDE.md](COMPLETE_GUIDE.md) for deep understanding
4. Try modifying views and see how it works!

