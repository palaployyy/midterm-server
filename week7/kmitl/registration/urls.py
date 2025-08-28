from django.urls import path
from .views import *

urlpatterns = [
    path('', StudentView.as_view(), name='home'),
    path('professor/', ProfessorView.as_view(), name='professor_list'),
    path('faculty/', FacultyView.as_view(), name='faculty_list'),

    path('student/', StudentView.as_view(), name='student_list'),
    path('student/create/', CreateStudentView.as_view(), name='create_student'),
]
