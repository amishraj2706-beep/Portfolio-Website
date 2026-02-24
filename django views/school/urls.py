from django.urls import path
from . import views

urlpatterns = [
    # FBV URLs - Student List and Detail
    path('students/', views.student_list, name='student_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/add/', views.add_student, name='add_student'),
    
    # CBV URLs - Course List and Detail
    path('courses/', views.CourseListView.as_view(), name='course_list'),
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course_detail'),
]
