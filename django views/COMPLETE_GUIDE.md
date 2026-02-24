# 🎓 Django School Management System - Complete Guide

## Overview
We've built a complete Django application with models, views (both FBV and CBV), forms, and templates. This guide will explain every component.

---

## 📁 Project Structure

```
django views/
├── manage.py                 # Django management script
├── myproject/                # Main project configuration
│   ├── settings.py          # Settings (database, apps, etc.)
│   ├── urls.py              # Main URL routing
│   └── wsgi.py              # Production server config
└── school/                   # Django app
    ├── migrations/           # Database migrations
    ├── templates/            # HTML templates
    ├── admin.py             # Admin configuration
    ├── forms.py             # Forms for data input
    ├── models.py            # Database models
    ├── urls.py              # App URL routing
    └── views.py             # Views (FBV & CBV)
```

---

## 🔧 Models Explained

### 1. **Teacher Model**
```python
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)      # Must be unique
    phone = models.CharField(max_length=15)
    created_at = models.DateTimeField(auto_now_add=True)  # Auto-set when created

    def __str__(self):
        return self.name  # How it shows in Django admin

    class Meta:
        ordering = ['name']  # Default ordering
```

**Key Points:**
- `auto_now_add=True`: Automatically sets the time when record is created
- `unique=True`: Ensures no two teachers have the same email
- `__str__()`: Returns the representation when printed

---

### 2. **Course Model**
```python
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='courses')
    created_at = models.DateTimeField(auto_now_add=True)
```

**Key Points:**
- `ForeignKey`: Links Course to Teacher (one teacher can have many courses)
- `on_delete=models.CASCADE`: If teacher is deleted, all their courses are deleted
- `related_name='courses'`: Access teacher's courses with `teacher.courses.all()`

---

### 3. **Student Model**
```python
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')
    age = models.IntegerField()
    enrollment_date = models.DateField(auto_now_add=True)
```

**Key Points:**
- Each student belongs to ONE course
- `related_name='students'`: Access course's students with `course.students.all()`

---

## 📝 Form Explained

### StudentForm
```python
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'course', 'age']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            # ... Bootstrap styling
        }
```

**What it does:**
- Automatically creates form fields from Student model
- `ModelForm` validates based on model requirements
- `widgets` customizes HTML rendering with Bootstrap classes

---

## 👁️ Views - Function-Based Views (FBV) for Student

### 1. **student_list() - FBV with Filtering, Ordering, and Pagination**

```python
def student_list(request):
    students = Student.objects.all()
    
    # FILTERING
    course_id = request.GET.get('course')
    if course_id:
        students = students.filter(course_id=course_id)
    
    # ORDERING
    order_by = request.GET.get('order', 'name')
    students = students.order_by(order_by)
    
    # PAGINATION
    paginator = Paginator(students, 5)  # 5 per page
    page_obj = paginator.get_page(request.GET.get('page'))
    
    return render(request, 'student_list.html', {
        'page_obj': page_obj,
        'students': page_obj.object_list,
    })
```

**Key Concepts:**
- `request.GET.get()`: Gets URL parameters (e.g., ?course=1&order=name)
- `filter()`: Narrows down queryset
- `.order_by()`: Sorts results
- `Paginator`: Splits data into pages (5 records per page)

**URL Parameters:**
- `?course=1` - Filter by course ID
- `?order=name` - Order by name (ascending)
- `?order=-name` - Order by name (descending)
- `?page=2` - Go to page 2

---

### 2. **student_detail() - FBV for Single Item**

```python
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)  # Get by ID, or 404 error
    return render(request, 'student_detail.html', {'student': student})
```

**Key Concepts:**
- `pk`: Primary Key (ID) from URL
- `get_object_or_404()`: Gets object or returns 404 error
- Displays all student info including course details

---

### 3. **add_student() - FBV with GET and POST**

```python
def add_student(request):
    if request.method == 'POST':        # Form submission
        form = StudentForm(request.POST)
        if form.is_valid():             # Validation passed
            form.save()                 # Save to database
            return redirect('student_list')  # Redirect
    else:                               # Initial GET request
        form = StudentForm()
    
    return render(request, 'add_student.html', {'form': form})
```

**How it works:**
1. **GET request**: Display empty form
2. **POST request**: 
   - Store form data
   - Validate (check email format, unique, etc.)
   - If valid: Save to database and redirect
   - If invalid: Display form with errors

---

## 👁️ Views - Class-Based Views (CBV) for Course

### 1. **CourseListView - CBV with Filtering, Ordering, and Pagination**

```python
class CourseListView(ListView):
    model = Course                    # Which model to use
    template_name = 'course_list.html'
    context_object_name = 'courses'   # Template variable name
    paginate_by = 5                   # 5 per page automatically!
    
    def get_queryset(self):
        queryset = Course.objects.all()
        
        # Filter
        teacher_name = self.request.GET.get('teacher')
        if teacher_name:
            queryset = queryset.filter(teacher__name__icontains=teacher_name)
        
        # Order
        order_by = self.request.GET.get('order', 'title')
        queryset = queryset.order_by(order_by)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['teacher_name'] = self.request.GET.get('teacher', '')
        return context
```

**Why CBV is Better:**
- Less code to write
- `paginate_by` automatically handles pagination
- Built-in methods for common tasks
- Easier to extend and reuse

**Key Method:**
- `get_queryset()`: Customize what data is fetched
- `get_context_data()`: Add extra data to template

---

### 2. **CourseDetailView - CBV for Single Item**

```python
class CourseDetailView(DetailView):
    model = Course
    template_name = 'course_detail.html'
    context_object_name = 'course'
    pk_url_kwarg = 'pk'
```

**What it does automatically:**
- Gets course by ID from URL
- Returns 404 if not found
- Passes course to template

---

## 🌐 URL Routing Explained

### school/urls.py
```python
urlpatterns = [
    # FBV URLs
    path('students/', views.student_list, name='student_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/add/', views.add_student, name='add_student'),
    
    # CBV URLs - .as_view() required for CBVs
    path('courses/', views.CourseListView.as_view(), name='course_list'),
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course_detail'),
]
```

**URL Patterns Explained:**
- `<int:pk>` - Captures integer ID from URL (e.g., `/students/5/`)
- `name=` - Named URL for use in templates: `{% url 'student_detail' student.id %}`
- `.as_view()` - Required for converting CBV class to view function

---

## 🎨 Templates Explained

### Base Template (base.html)
- Shared HTML structure for all pages
- Navigation bar with links
- Bootstrap CSS for styling
- `{% block content %}` - Where page-specific content goes

### Student List (student_list.html)
**Features:**
1. **Filter by Course** - Dropdown to select course
2. **Order by** - Sort by name, age, or enrollment date
3. **Pagination** - Shows 5 records per page
4. **Previous/Next buttons** - Navigate between pages
5. **View button** - Link to student detail

**Django Template Tags:**
- `{% for %}` - Loop through items
- `{% if %}` - Conditional logic
- `{{ }}` - Display variables
- `{% url %}` - Generate URLs by name
- `{% csrf_token %}` - Security in forms

### Add Student Form (add_student.html)
**Features:**
1. **Form rendering** - Auto-generated from StudentForm
2. **Error display** - Shows validation errors
3. **Bootstrap styling** - Nice looking form
4. **Cancel button** - Back to student list

---

## 🚀 How to Use

### 1. **Start the Server**
```bash
python3 manage.py runserver
```
Visit: http://127.0.0.1:8000/

### 2. **Add Admin Data**
Go to: http://127.0.0.1:8000/admin/
- Username: `admin`
- Password: `admin123`

Add:
1. Teachers first
2. Courses (link to teachers)
3. Students (link to courses)

### 3. **Test Features**

**Student List** (http://127.0.0.1:8000/students/)
- Uses FBV `student_list()`
- Filter by course
- Sort by name/age/date
- View paginated results (5 per page)

**Student Detail** (http://127.0.0.1:8000/students/1/)
- Uses FBV `student_detail()`
- Shows student + course details

**Add Student** (http://127.0.0.1:8000/students/add/)
- Uses FBV `add_student()`
- Fill form and submit
- Gets redirected to student list

**Course List** (http://127.0.0.1:8000/courses/)
- Uses CBV `CourseListView`
- Filter by teacher name
- Paginated (5 per page)

**Course Detail** (http://127.0.0.1:8000/courses/1/)
- Uses CBV `CourseDetailView`
- Shows all enrolled students

---

## 📊 Filtering Query Examples

### Get students from Course ID 1
```python
Student.objects.filter(course_id=1)
```

### Filter with `Q` objects (AND/OR logic)
```python
from django.db.models import Q
Student.objects.filter(Q(age__gt=18) | Q(course_id=1))
```

### Search by name (case-insensitive)
```python
Student.objects.filter(name__icontains='john')
```

### Order by multiple fields
```python
Student.objects.order_by('course', '-age')  # Course first, then age descending
```

---

## ⚡ Key Django Concepts Summary

| Concept | Explanation |
|---------|-------------|
| **Model** | Database table (Student, Course, Teacher) |
| **View** | Processes request and returns response |
| **FBV** | Function-Based View (simpler, more control) |
| **CBV** | Class-Based View (less code, reusable) |
| **Template** | HTML file with Django tags |
| **Form** | Input validation and rendering |
| **URL** | Route between user request and view |
| **Migration** | Database schema change |
| **Pagination** | Splitting data into pages |
| **Filter** | Narrow down data |
| **QuerySet** | Database query results |

---

## 🐛 Common Issues & Solutions

### 1. **"No such table" error**
```bash
python3 manage.py migrate
```

### 2. **"Page not found" (404)**
- Check if URL pattern matches
- Check if object ID exists in database

### 3. **Form validation errors**
- Make sure email format is valid
- Check unique fields aren't duplicated

### 4. **Admin panel not showing models**
- Restart server
- Check if app is in `INSTALLED_APPS`
- Check `admin.py` registration

---

## 🎯 Learning Path

1. ✅ Understand Models (relationships)
2. ✅ Learn FBV basics (filtering, pagination)
3. ✅ Learn CBV (simpler alternative)
4. ✅ Forms (validation, rendering)
5. ✅ Templates (loops, conditionals, tags)
6. ✅ URL routing (connecting everything)

---

## 📚 Additional Resources

- Django Official Docs: https://docs.djangoproject.com/
- Django Models: https://docs.djangoproject.com/en/4.2/topics/db/models/
- Django Views: https://docs.djangoproject.com/en/4.2/topics/http/views/
- Django Forms: https://docs.djangoproject.com/en/4.2/topics/forms/

---

**Happy Learning! 🚀**
