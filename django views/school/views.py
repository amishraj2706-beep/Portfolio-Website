from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Student, Course
from .forms import StudentForm


# ==================== FUNCTION-BASED VIEWS (FBV) FOR STUDENT ====================

def student_list(request):
    """
    FBV to display list of students with filtering, ordering, and pagination
    
    Query parameters:
    - course: Filter by course ID
    - order: Order by field name
    - page: Page number
    """
    
    # Get all students
    students = Student.objects.all()
    
    # FILTERING: Filter by course if 'course' parameter is provided
    course_id = request.GET.get('course')
    if course_id:
        students = students.filter(course_id=course_id)
    
    # ORDERING: Order by name if 'order' parameter is provided
    order_by = request.GET.get('order', 'name')
    if order_by in ['name', '-name', 'age', '-age', 'enrollment_date', '-enrollment_date']:
        students = students.order_by(order_by)
    
    # PAGINATION: 5 records per page
    paginator = Paginator(students, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get all courses for the filter dropdown
    courses = Course.objects.all()
    
    context = {
        'page_obj': page_obj,
        'students': page_obj.object_list,
        'courses': courses,
        'selected_course': course_id,
        'order_by': order_by,
    }
    
    return render(request, 'student_list.html', context)


def student_detail(request, pk):
    """
    FBV to display details of a single student
    
    Args:
        pk: Primary key (ID) of the student
    """
    
    # Get the student by ID, or return 404 if not found
    student = get_object_or_404(Student, pk=pk)
    
    context = {'student': student}
    return render(request, 'student_detail.html', context)


def add_student(request):
    """
    FBV to add a new student (Handles both GET and POST requests)
    
    GET: Display the form
    POST: Process the form submission and save the student
    """
    
    if request.method == 'POST':
        # Handle POST request - form submission
        form = StudentForm(request.POST)
        if form.is_valid():
            # Save the form and create a new Student
            form.save()
            # Redirect to student list after successful creation
            return redirect('student_list')
    else:
        # Handle GET request - display empty form
        form = StudentForm()
    
    context = {'form': form}
    return render(request, 'add_student.html', context)


# ==================== CLASS-BASED VIEWS (CBV) FOR COURSE ====================

class CourseListView(ListView):
    """
    CBV to display list of courses with filtering, ordering, and pagination
    
    This view automatically:
    - Queries all Course objects
    - Paginates by 5 per page
    - Allows filtering and ordering via GET parameters
    """
    
    model = Course
    template_name = 'course_list.html'
    context_object_name = 'courses'  # Use 'courses' in template instead of 'object_list'
    paginate_by = 5  # Pagination: 5 records per page
    
    def get_queryset(self):
        """
        Override the default queryset to add filtering and ordering
        """
        
        queryset = Course.objects.all()
        
        # FILTERING: Filter by teacher name if 'teacher' parameter is provided
        teacher_name = self.request.GET.get('teacher')
        if teacher_name:
            queryset = queryset.filter(teacher__name__icontains=teacher_name)
        
        # ORDERING: Order the results
        order_by = self.request.GET.get('order', 'title')
        if order_by in ['title', '-title', 'created_at', '-created_at']:
            queryset = queryset.order_by(order_by)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        """
        Add extra context to the template
        """
        context = super().get_context_data(**kwargs)
        context['teacher_name'] = self.request.GET.get('teacher', '')
        context['order_by'] = self.request.GET.get('order', 'title')
        return context


class CourseDetailView(DetailView):
    """
    CBV to display details of a single course
    """
    
    model = Course
    template_name = 'course_detail.html'
    context_object_name = 'course'
    pk_url_kwarg = 'pk'  # URL parameter name for the primary key

