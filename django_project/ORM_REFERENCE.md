# Django ORM - Quick Reference Guide

## Project Structure
```
django_project/
├── manage.py
├── orm_demo.py
├── venv/
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   └── manage.py
└── main/
    ├── models.py
    ├── migrations/
    └── admin.py
```

## Database Tables Created
- **Course**: title, created_at
- **Student**: name, age, course (ForeignKey), email, created_at

---

## Common ORM Operations

### 1. CREATE
```python
# Create single object
course = Course.objects.create(title="Python")

# Create with variables
student = Student.objects.create(
    name="John",
    age=22,
    course=course,
    email="john@example.com"
)
```

### 2. READ (Retrieve)
```python
# Get all
Student.objects.all()

# Get single object
Student.objects.get(id=1)  # Throws error if not found

# Filter multiple
Student.objects.filter(age=22)

# First/Last
Student.objects.first()
Student.objects.last()

# Count
Student.objects.count()

# Check if exists
Student.objects.filter(age__gt=20).exists()
```

### 3. UPDATE
```python
# Update single object
student = Student.objects.get(id=1)
student.age = 23
student.save()

# Bulk update
Student.objects.filter(age__lt=20).update(age=20)
```

### 4. DELETE
```python
# Delete single
student = Student.objects.get(id=1)
student.delete()

# Delete multiple
Student.objects.filter(age__lt=18).delete()

# Delete all
Student.objects.all().delete()
```

---

## Filter Lookups (Field Lookups)

| Lookup | Example | Meaning |
|--------|---------|---------|
| `__exact` | `age__exact=22` | Exact match (default) |
| `__gt` | `age__gt=20` | Greater than |
| `__gte` | `age__gte=20` | Greater than or equal |
| `__lt` | `age__lt=30` | Less than |
| `__lte` | `age__lte=30` | Less than or equal |
| `__in` | `age__in=[19,25]` | In list |
| `__contains` | `name__contains='a'` | Contains substring |
| `__icontains` | `name__icontains='a'` | Case-insensitive contains |
| `__startswith` | `name__startswith='J'` | Starts with |
| `__endswith` | `name__endswith='n'` | Ends with |
| `__isnull` | `email__isnull=True` | Is NULL |

---

## Advanced Queries

### Ordering
```python
# Ascending
Student.objects.order_by('age')

# Descending
Student.objects.order_by('-age')

# Multiple fields
Student.objects.order_by('age', '-name')
```

### Slicing (Limit & Offset)
```python
# First 5
Student.objects.all()[:5]

# Skip first 5, take next 5
Student.objects.all()[5:10]
```

### Get Specific Fields
```python
# As dictionaries
Student.objects.values('name', 'age')

# As tuples
Student.objects.values_list('name', 'age')

# Flat list (single field only)
Student.objects.values_list('name', flat=True)
```

### Aggregation
```python
from django.db.models import Count, Avg, Max, Min, Sum

# Count per group
Course.objects.annotate(student_count=Count('students'))

# Average
Student.objects.aggregate(Avg('age'))

# Min/Max
Student.objects.aggregate(Max('age'), Min('age'))

# Sum
Student.objects.aggregate(Sum('age'))
```

### Related Objects (ForeignKey)
```python
# Filter by related field
Student.objects.filter(course__title="Python")

# Reverse relation (from Course)
python_course = Course.objects.get(title="Python")
python_course.students.all()
```

### Combining Filters (Q objects for complex queries)
```python
from django.db.models import Q

# AND (default)
Student.objects.filter(age__gt=20, name__startswith='J')

# OR
Student.objects.filter(Q(age__gt=20) | Q(name='Ali'))

# NOT
Student.objects.filter(~Q(age=22))

# Complex
Student.objects.filter(
    (Q(age__gt=20) & Q(course__title="Python")) |
    Q(name="Ali")
)
```

---

## How to Use Django Shell

```bash
# Enter Django shell
python manage.py shell

# Then in shell, import and use:
from main.models import Course, Student

# Try any ORM operations
students = Student.objects.all()
print(students)

# Exit with Ctrl+D or exit()
```

---

## Run the Demo
```bash
# Activate virtual environment
source venv/bin/activate

# Run demo script
python orm_demo.py
```

---

## Common Patterns

### Get or Create
```python
from django.db.models import get_object_or_404

student = get_object_or_404(Student, id=1)  # Shows 404 if not found
```

### Filter or Create
```python
student, created = Student.objects.get_or_create(
    name="John",
    defaults={'age': 22, 'course_id': 1}
)
```

### Update or Create
```python
student, created = Student.objects.update_or_create(
    id=1,
    defaults={'age': 23, 'name': 'John Updated'}
)
```

---

## Performance Tips

- Use `select_related()` for ForeignKey (one-to-one)
- Use `prefetch_related()` for reverse relations
- Use `values()` / `values_list()` to get only needed fields
- Use `defer()` to exclude specific fields
- Use `only()` to fetch only specific fields

```python
# Efficient queries
Student.objects.select_related('course')
Student.objects.prefetch_related('course')
Student.objects.values_list('name', flat=True)
```

---

## Troubleshooting

| Error | Cause | Solution |
|-------|-------|----------|
| `DoesNotExist` | Object doesn't exist | Use `.filter()` instead of `.get()` |
| `MultipleObjectsReturned` | Multiple objects match | Use `.filter()` instead of `.get()` |
| `IntegrityError` | Violates database constraint | Check required fields and uniqueness |
| `FieldError` | Invalid field name | Check spelling and model definition |

---

## Documentation & Resources
- Official Docs: https://docs.djangoproject.com/en/4.2/topics/db/models/
- QuerySet API: https://docs.djangoproject.com/en/4.2/ref/models/querysets/
- Field Lookups: https://docs.djangoproject.com/en/4.2/topics/db/models/querysets/#field-lookups
