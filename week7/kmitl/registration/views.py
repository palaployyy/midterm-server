from django.shortcuts import render, redirect
from django.views import View
from .models import *

class StudentView(View):
    def get(self, request):
        search = request.GET.get("search", "")
        field = request.GET.get("filter", "")

        student_list = Student.objects.all()

        if search:
            if field == 'fullname':
                student_list = student_list.filter(
                    first_name__icontains=search) | student_list.filter(last_name__icontains=search)
            elif field == 'email':
                student_list = student_list.filter(studentprofile__email__icontains=search)
            elif field == 'faculty':
                student_list = student_list.filter(faculty__name__icontains=search)

        context = {
            'student_list': student_list,
            'total': student_list.count(),
            'search': search,
            'filter': field
        }
        return render(request, "index.html", context)

class CreateStudentView(View):
    def get(self, request):
        faculties = Faculty.objects.all()
        sections = Section.objects.all()
        context = {
            'faculties': faculties, 
            'sections': sections
        }
        return render(request, 'create_student.html', context)

    def post(self, request):
        student_id = request.POST.get('student_id')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        faculty_id = request.POST.get('faculty')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        address = request.POST.get('address')
        section_ids = request.POST.getlist('section_ids')
        
        faculty = Faculty.objects.get(id=faculty_id)
        new_student = Student.objects.create(
            student_id=student_id,
            first_name=first_name,
            last_name=last_name,
            faculty=faculty
        )
        
        student_profile = StudentProfile.objects.create(
            student=new_student,
            email=email,
            phone_number=phone_number,
            address=address
        )
        
        for section_id in section_ids:
            section = Section.objects.get(id=section_id)
            new_student.enrolled_sections.add(section)

        return redirect('student_list')

class ProfessorView(View):
    def get(self, request):
        search = request.GET.get("search", "")
        field = request.GET.get("filter", "")

        professor_list = Professor.objects.all()

        if search:
            if field == 'fullname':
                professor_list = professor_list.filter(
                    first_name__icontains=search) | professor_list.filter(last_name__icontains=search)
            elif field == 'faculty':
                professor_list = professor_list.filter(faculty__name__icontains=search)

        context = {
            'professor_list': professor_list,
            'total': professor_list.count(),
            'search': search,
            'filter': field
        }
        return render(request, "professor.html", context)

class FacultyView(View):
    def get(self, request):
        search = request.GET.get("search", "")

        faculty_list = Faculty.objects.all()

        if search:
            faculty_list = faculty_list.filter(name__icontains=search)

        context = {
            'faculty_list': faculty_list,
            'total': faculty_list.count(),
            'search': search
        }
        return render(request, "faculty.html", context)
