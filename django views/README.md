# 🎓 Django School Management System

A complete Django application demonstrating Function-Based Views (FBV) and Class-Based Views (CBV) with filtering, ordering, and pagination.

---

## 🚀 Quick Start

### 1. Start the Server
```bash
cd /Users/amish/Desktop/VS-code-Codes/"django views"
python3 manage.py runserver
```

### 2. Visit the Application
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

### 3. Admin Credentials
- **Username**: `admin`
- **Password**: `admin123`

---

## 🎯 What's Included

### ✅ Models (3)
- **Teacher**: Name, Email, Phone
- **Course**: Title, Description, Teacher (ForeignKey)
- **Student**: Name, Email, Course (ForeignKey), Age

### ✅ Views (5)
- **FBV - Student List**: With filtering, ordering, pagination
- **FBV - Student Detail**: Single student information
- **FBV - Add Student**: Form (GET request shows form, POST saves data)
- **CBV - Course List**: With filtering, ordering, pagination
- **CBV - Course Detail**: With enrolled students list

### ✅ Features (3)
✨ **Filtering**: By course/teacher  
✨ **Ordering**: By name, age, date, or title  
✨ **Pagination**: 5 records per page

---

## 📚 Documentation Files

Read these files in order to understand everything:

### 1. **[QUICK_START.md](QUICK_START.md)** ⭐ START HERE
- Available URLs and how to use them
- Query parameter examples
- Common Django commands
- Testing checklist

### 2. **[FBV_VS_CBV_GUIDE.md](FBV_VS_CBV_GUIDE.md)** 📖 ESSENTIAL READING
- What are FBV and CBV
- Side-by-side code comparisons
- When to use each approach
- Common CBV classes reference

### 3. **[COMPLETE_GUIDE.md](COMPLETE_GUIDE.md)** 📚 DEEP DIVE
- Complete code explanations
- Model relationships explained
- Forms and validation
- Template tags explained
- Common errors and fixes

---

## 📍 Key URLs

### Students (Function-Based Views)
```
/students/                          List all students
/students/1/                        View student#1 details
/students/add/                      Add new student form
```

**Query Parameters:**
- `?course=1` - Filter by course
- `?order=name` or `?order=-name` - Sort
- `?page=2` - Go to page 2

### Courses (Class-Based Views)
```
/courses/                           List all courses
/courses/1/                         View course#1 details
```

**Query Parameters:**
- `?teacher=John` - Search by teacher name
- `?order=-title` - Sort
- `?page=2` - Go to page 2

---

## 🛠️ Technology Stack

- **Backend**: Django 4.2.28
- **Database**: SQLite (default)
- **Python**: 3.9.6
- **Frontend**: Bootstrap 5 (CSS framework)

---

## 📁 Project Structure

```
django views/
├── manage.py                   Django CLI
├── populate_data.py           Sample data script
├── QUICK_START.md             Quick reference
├── FBV_VS_CBV_GUIDE.md        FBV vs CBV explanation
├── COMPLETE_GUIDE.md          Complete documentation
│
├── myproject/                 Main project config
│   ├── settings.py           Database, apps config
│   ├── urls.py               Main URL routing
│   └── wsgi.py               Production config
│
└── school/                    Django app
    ├── migrations/            Database changes
    ├── templates/             HTML files
    │   ├── base.html         Base template
    │   ├── student_list.html
    │   ├── student_detail.html
    │   ├── add_student.html
    │   ├── course_list.html
    │   └── course_detail.html
    ├── admin.py              Admin configuration
    ├── forms.py              StudentForm class
    ├── models.py             Teacher, Course, Student
    ├── urls.py               App URL routing
    └── views.py              All 5 views
```

---

## 🔑 Key Concepts

### Models
**Database tables with relationships:**
- One Teacher → Many Courses → Many Students
- Use `ForeignKey` to create relationships
- Use `related_name` to access reverse relations

### Function-Based Views (FBV)
**Python functions that handle requests:**
- Entry: `request` object
- Exit: `response` object (HTML, JSON, redirect)
- Manual control over everything
- Good for simple/custom logic

### Class-Based Views (CBV)
**Python classes that handle requests:**
- Inherit from `django.views.generic` classes
- Less code, automatic features
- Good for standard operations
- Easier to extend

### Pagination
**Split data into pages:**
```python
# FBV approach
paginator = Paginator(data, 5)  # 5 per page
page_obj = paginator.get_page(request.GET.get('page'))

# CBV approach  
paginate_by = 5  # Automatic!
```

### Filtering & Ordering
**Narrow down and sort data:**
```python
# Filtering
queryset = queryset.filter(course_id=1)

# Ordering
queryset = queryset.order_by('name')  # Ascending
queryset = queryset.order_by('-name')  # Descending
```

---

## 📊 Sample Data

The database is pre-populated with:
- **3 Teachers**: Dr. John Smith, Ms. Sarah Johnson, Prof. Michael Brown
- **5 Courses**: Python, Web Dev, Database, Data Science, Mobile App
- **15 Students**: Alice, Bob, Charlie, Diana... Sofia

Total: **3 Teachers** + **5 Courses** + **15 Students**

---

## 🎨 Example: Student List Page

Shows all students with:
1. **Filter Section** - By course
2. **Sort Section** - By name, age, date
3. **Table** - Student data
4. **Pagination** - 5 per page with navigation

Try these URLs:
```
/students/                                    All students
/students/?course=1                          Only Python course
/students/?order=-age                        Oldest first
/students/?course=1&order=name&page=2        Filtered + sorted + page 2
```

---

## 💻 Behind the Scenes

What happens when you visit `/students/`:

1. Django matches URL to `student_list()` function
2. Function gets all students
3. Checks for filter (course), order, page parameters
4. Creates Paginator object
5. Builds context dictionary
6. Renders HTML template with data
7. Returns HTML to browser

```
Browser Request → URL Router → FBV Function → Query DB → 
Build Context → Render Template → HTML Response → Browser Display
```

---

## 🐛 Troubleshooting

### Server won't start
```bash
# Check if port 8000 is in use
# Try a different port
python3 manage.py runserver 8001
```

### "No such table" error
```bash
# Apply migrations
python3 manage.py migrate
```

### Template not found
```bash
# Check templates/ folder exists at school/templates/
mkdir -p school/templates/
```

### Form not validating
```python
# Check form.errors in template:
{% if form.errors %}
    {{ form.errors }}
{% endif %}
```

---

## 🎯 Learning Path

**Week 1: Basics**
1. Read [QUICK_START.md](QUICK_START.md)
2. Test all URLs in browser
3. Add/view data via admin panel

**Week 2: Understanding Views**
1. Read [FBV_VS_CBV_GUIDE.md](FBV_VS_CBV_GUIDE.md)
2. Compare FBV student list with CBV course list
3. Modify filtering logic

**Week 3: Deep Dive**
1. Read [COMPLETE_GUIDE.md](COMPLETE_GUIDE.md)
2. Study each template
3. Try adding more fields to models

**Week 4: Practice**
1. Add new model (e.g., Assignment)
2. Create FBV and CBV views
3. Add filtering/sorting/pagination

---

## 🚀 Next Steps

### Easy (15 mins)
- [ ] Add more fields to Student (GPA, graduation_date)
- [ ] Add a search feature for student names
- [ ] Change pagination from 5 to 10 records

### Medium (1 hour)
- [ ] Add an Assignment model (Course → Many Assignments)
- [ ] Create FBV to view assignments
- [ ] Add deadline filtering

### Hard (3+ hours)
- [ ] Add UpdateView and DeleteView for Students
- [ ] Create a grade system
- [ ] Add user authentication (LoginView, LogoutView)

---

## 📚 Additional Resources

- [Django Official Documentation](https://docs.djangoproject.com/)
- [Django Models Reference](https://docs.djangoproject.com/en/4.2/topics/db/models/)
- [Django Views Documentation](https://docs.djangoproject.com/en/4.2/topics/http/views/)
- [Django Templates Guide](https://docs.djangoproject.com/en/4.2/topics/templates/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)

---

## ⚡ Command Reference

```bash
# Start development server
python3 manage.py runserver

# Create migrations
python3 manage.py makemigrations

# Apply migrations
python3 manage.py migrate

# Create superuser
python3 manage.py createsuperuser

# Open Django shell
python3 manage.py shell

# Run tests
python3 manage.py test
```

---

## 📞 Support

If you get stuck:
1. Check [QUICK_START.md](QUICK_START.md) for URLs
2. Read [FBV_VS_CBV_GUIDE.md](FBV_VS_CBV_GUIDE.md) for view explanations  
3. Study [COMPLETE_GUIDE.md](COMPLETE_GUIDE.md) for detailed code
4. Check error message in terminal or Django debug page

---

## 🎉 Congratulations!

You now have a working Django application with:
- ✅ Multiple models with relationships
- ✅ Function-Based Views with advanced features
- ✅ Class-Based Views for efficiency
- ✅ Forms for data input
- ✅ Professional templates with Bootstrap
- ✅ Filtering, sorting, and pagination

**You're on your way to becoming a Django developer!** 🚀

Start with [QUICK_START.md](QUICK_START.md) →

---

**Created:** February 20, 2026  
**Django Version:** 4.2.28  
**Python Version:** 3.9.6
