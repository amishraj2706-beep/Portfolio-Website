# 🏗️ Django Application Architecture Diagram

## 1. URL Request Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                     USER BROWSER                                 │
│                 Visits: /students/                              │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                  myproject/urls.py                              │
│              (includes school.urls)                             │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   school/urls.py                                │
│    path('students/', views.student_list, name='...')           │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│               View Function: student_list()                     │
│  Handles filtering, ordering, pagination logic                 │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│            school/models.py: Student.objects.all()             │
│         (Queries database for students)                        │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                  Database (SQLite)                              │
│         SELECT * FROM school_student;                          │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│           View processes data, builds context                  │
│   context = {'page_obj': ..., 'students': [...]}              │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│         school/templates/student_list.html                     │
│    (Renders context with loops, conditions, Bootstrap)         │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│               HTML + CSS (Bootstrap) Response                  │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│              Browser Displays Student List                     │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. Model Relationships

```
DATABASE SCHEMA:

┌──────────────────────┐
│      TEACHER         │
├──────────────────────┤
│ id          [PK]     │
│ name        String   │
│ email       Email    │
│ phone       String   │
│ created_at  DateTime │
└──────────┬───────────┘
           │ One-to-Many
           │ (related_name='courses')
           │
           ▼
┌──────────────────────┐
│      COURSE          │
├──────────────────────┤
│ id          [PK]     │
│ title       String   │
│ description Text     │
│ teacher_id  [FK]──────── Django creates automatically
│ created_at  DateTime │
└──────────┬───────────┘
           │ One-to-Many
           │ (related_name='students')
           │
           ▼
┌──────────────────────┐
│      STUDENT         │
├──────────────────────┤
│ id              [PK] │
│ name            Str  │
│ email           Email│
│ course_id       [FK] │
│ age             Int  │
│ enrollment_date Date │
└──────────────────────┘

RELATIONSHIPS:
Teacher (1) ──────────── (Many) Course
                          ◄─────── (1) ──────── (Many) Student
```

---

## 3. MVC Architecture (Model-View-Template in Django)

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐    │
│  │                     MODEL                              │    │
│  │                                                         │    │
│  │  school/models.py                                      │    │
│  │  ├── Teacher(name, email, phone)                       │    │
│  │  ├── Course(title, description, teacher_FK)           │    │
│  │  └── Student(name, email, course_FK, age)            │    │
│  │                                                         │    │
│  │  • Defines database table structure                    │    │
│  │  • Enforces data validation                            │    │
│  │  • Handles relationships                               │    │
│  │                                                         │    │
│  └────────┬───────────────────────────────────────────────┘    │
│           │                                                      │
│           │ QuerySet (get data)                                │
│           │ Save (store data)                                  │
│           │ Delete (remove data)                               │
│           │                                                      │
│ ┌─────────▼─────────────────────────────────────────────────┐  │
│ │                      VIEW                                 │  │
│ │                                                            │  │
│ │  school/views.py                                          │  │
│ │  ├── student_list()        [FBV]                         │  │
│ │  ├── student_detail()      [FBV]                         │  │
│ │  ├── add_student()         [FBV]                         │  │
│ │  ├── CourseListView        [CBV]                         │  │
│ │  └── CourseDetailView      [CBV]                         │  │
│ │                                                            │  │
│ │  • Receives request from user                             │  │
│ │  • Queries model (GET data)                               │  │
│ │  • Processes data (filter, sort, paginate)                │  │
│ │  • Builds context to pass to template                     │  │
│ │  • Handles form submissions (POST)                        │  │
│ │                                                            │  │
│ └──────────┬──────────────────────────────────────────────┘   │
│            │                                                    │
│            │ context = {'students': [...], 'page_obj': ...}   │
│            │                                                    │
│ ┌──────────▼──────────────────────────────────────────────┐   │
│ │                    TEMPLATE                              │   │
│ │                                                          │   │
│ │  school/templates/student_list.html                    │   │
│ │  ├── base.html                                         │   │
│ │  ├── {% for student in students %}                    │   │
│ │  ├── {% if page_obj.has_next %}                       │   │
│ │  ├── {{ student.name }}                               │   │
│ │  └── Bootstrap CSS                                    │   │
│ │                                                          │   │
│ │  • HTML with Django template tags                      │   │
│ │  • Loop through data ({% for %})                       │   │
│ │  • Conditional rendering ({% if %})                   │   │
│ │  • Display variables ({{ }})                           │   │
│ │  • Generate URLs ({% url %})                           │   │
│ │  • Apply filters (|)                                    │   │
│ │                                                          │   │
│ └──────────┬──────────────────────────────────────────────┘   │
│            │                                                    │
│            │ Renders HTML + CSS                                │
│            │                                                    │
│            ▼                                                    │
│         HTML Response                                          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 4. FBV vs CBV Comparison Visual

```
FUNCTION-BASED VIEW (FBV)              CLASS-BASED VIEW (CBV)
─────────────────────────────────────────────────────────────────

def student_list(request):            class StudentListView(ListView):
    ╔═══════════════════╗                 model = Student
    ║ Manual Steps      ║                 paginate_by = 5
    ╠═══════════════════╣
 1. Get all data        ║        vs       ▲ Automatic
    students =         ║                 │ __init__()
    Student.objects.all│                 │ setup()
                       ║                 │ dispatch()
 2. Filter             ║                 ▼ get_queryset() [OVERRIDE]
    if course_id:      ║                 ▼ get_paginate_by()
    students =         ║                 ▼ paginate_queryset() ✓AUTO
    students.filter()  ║                 ▼ get_context_data() [OVERRIDE]
                       ║                 ▼ render_to_response()
 3. Order              ║                 
    students =         ║         Lines: 3 vs 50+
    students.order_by()║         Readable: Medium vs High
                       ║         Reusable: Low vs High
 4. Paginate ╔═════════╩═════════╗
    paginator║                   ║
    page_obj║                   ║

 5. Build context ║               Built-in
    context = {}║               ✓ Automatic
                ║
 6. Render template║
    return render()║
    ╚═════════════╝

COMPLEXITY:        Simple Code    Complex Features
CONTROL:           Total          Limited
REUSABILITY:       Low            High
LEARNING CURVE:    Gentle         Steep
BEST FOR:          Custom Logic   Standard CRUD
```

---

## 5. Request Processing with Filtering & Pagination

```
USER visits: /students/?course=1&order=-age&page=2

       │
       ▼
┌──────────────────────────────────────────┐
│  URL Router recognizes /students/        │
│  Calls: student_list(request)           │
└──────────────────┬───────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────────────────┐
│  Function processes request parameters                   │
│                                                          │
│  course_id = request.GET.get('course')   ──→ "1"      │
│  order_by = request.GET.get('order')     ──→ "-age"   │
│  page_num = request.GET.get('page')      ──→ "2"      │
└──────────────────┬───────────────────────────────────────┘
                   │
                   ├─────────────────────────────────────┐
                   │                                     │
        STEP 1: Query                                   │
        --------                                        │
        students = Student.objects.all()               │
        │ [Alice, Bob, Charlie, Diana, Evan,   (ALL)   │
        │  Fiona, George, Hannah, ...]                 │
        │                                               │
        ├─────────────────────────────────────────────┤
                   │
                   ▼
        STEP 2: Filter
        --------
        students = students.filter(course_id=1)
        │
        │ [Alice, Diana, Hannah, Maria]  (4 from Py)  │
        │                                               │
        ├─────────────────────────────────────────────┤
                   │
                   ▼
        STEP 3: Order
        --------
        students = students.order_by('-age')
        │
        │ [Diana(22), Alice(21), Hannah(20), Maria(19)]│
        │                                               │
        ├─────────────────────────────────────────────┤
                   │
                   ▼
        STEP 4: Paginate
        --------
        paginator = Paginator(students, 5)
        page_obj = paginator.get_page(2)
        │
        │ Page 1 (5/page): items 1-4                   │
        │ Page 2 (5/page): [Nothing - exceeds]         │
        │                                               │
        │ Result: Shows items from Diana to Hannah    │
        │                                               │
        └─────────────────────────────────────────────┘

                   ▼
┌──────────────────────────────────────────┐
│  Build context dictionary                │
│  {'page_obj': page_obj,                  │
│   'students': [Diana, Alice, Hannah],    │
│   'courses': [...],                      │
│   'selected_course': '1',                │
│   'order_by': '-age'}                    │
└──────────────────┬───────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────┐
│  Render template with context            │
│  render(req, 'student_list.html', ctx)  │
└──────────────────┬───────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────┐
│  HTML Template Processing                    │
│                                              │
│  {% for student in students %}              │
│    <tr>                                      │
│      <td>{{ student.name }}</td>            │
│      <td>{{ student.course.title }}</td>    │
│      <td>{{ student.age }}</td>             │
│    </tr>                                     │
│  {% endfor %}                               │
│                                              │
│  {% if page_obj.has_next %}                │
│    <a href="?page={{ next }}">Next</a>     │
│  {% endif %}                                │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────┐
│     HTML Response                            │
│     ──────────────                          │
│                                              │
│     <table>                                  │
│       <tr><td>Diana</td><td>22</td></tr>    │
│       <tr><td>Alice</td><td>21</td></tr>    │
│       <tr><td>Hannah</td><td>20</td></tr>   │
│     </table>                                 │
│     <a href="?page=1">Previous</a>          │
│     <a href="?page=1">1</a>                 │
│     <span>2</span> (current)                │
│                                              │
│     [Page 2 of 1]                           │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
            BROWSER DISPLAYS
```

---

## 6. Data Flow For Form Submission (POST Request)

```
USER fills form and clicks "Add Student"

       │
       ▼
┌─────────────────────────────────────────────────────────┐
│  Browser sends POST request to /students/add/          │
│  Data: name="Alice", email="alice@...", course="1"...  │
└──────────────────┬────────────────────────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────────────────────┐
│  Django Router → add_student(request) FBV             │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
        ┌──────────────────────────────────┐
        │ if request.method == 'POST':     │
        │     form = StudentForm(POST_DATA)│
        │                                  │
        │     if form.is_valid():          │
        │     ┌─────────────────────────┐  │
        │     │ VALIDATE DATA           │  │
        │     │ ✓ Email format valid?   │  │
        │     │ ✓ Email not duplicate?  │  │
        │     │ ✓ Age is integer?       │  │
        │     │ ✓ Course valid?         │  │
        │     └─────────────────────────┘  │
        │                                  │
        ├─ VALID ─────┬─── INVALID ───┐   │
        │              │                │   │
        ▼              ▼                ▼   │
    form.save()    form.errors   render form
        │              │           with errors
        │              │                │
        ▼              │                │
    SAVE TO DB        │                │
    Student created   │                │
        │              │                │
        └─────┬────────┘                │
              │                         │
              ▼                         │
    redirect('student_list')            │
        │                               │
        ▼                               ▼
    [SUCCESS]                    [SHOW FORM WITH ERRORS]
```

---

## 7. File Structure & Dependencies

```
myproject/settings.py
├─ INSTALLED_APPS = ['school']
│
school/
├─ models.py
│  ├─ class Teacher
│  ├─ class Course
│  └─ class Student
│
├─ views.py
│  ├─ student_list()          [FBV]  ▶ queries Models
│  ├─ student_detail()        [FBV]  ▶ queries Models
│  ├─ add_student()           [FBV]  ▶ uses Forms
│  ├─ CourseListView          [CBV]  ▶ queries Models
│  └─ CourseDetailView        [CBV]  ▶ queries Models
│
├─ forms.py
│  └─ class StudentForm       ▶ validates Student data
│
├─ urls.py
│  └─ urlpatterns             ▶ routes to views
│
├─ admin.py
│  └─ Register Models         ▶ shows in admin panel
│
└─ templates/
   ├─ base.html               ▶ extends to other templates
   ├─ student_list.html       ▶ uses context from views
   ├─ student_detail.html     ▶ displays single student
   ├─ add_student.html        ▶ displays form
   ├─ course_list.html        ▶ uses context from views
   └─ course_detail.html      ▶ displays course + students
```

---

## 8. Request Lifecycle Summary

```
REQUEST COMES IN
     │
     ├──→ URL Router (urls.py)
     │    Matches: /students/ or /courses/ etc
     │    Selects: View function or class
     │
     ├──→ View (views.py)
     │    ├─ FBV: Function processes request
     │    └─ CBV: Class methods execute
     │
     ├──→ Model (models.py)
     │    Queries or saves data from/to database
     │
     ├──→ Form (forms.py) [if POST]
     │    Validates user input
     │
     ├──→ Template (templates/*.html)
     │    Renders HTML with data (context)
     │
     └──→ RESPONSE
          Browser displays HTML page
```

---

**Understanding these diagrams will help you:✨**
- Realize where each file fits
- Understand data flow
- Debug issues
- Design new features
