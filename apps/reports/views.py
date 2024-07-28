from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import ReportStudents
from .forms import ReportStudentsForm  # We will create this form below
from apps.corecode.models import Session, AcademicTerm, StudentClass, Year, CostSchool2
from django.views.generic import ListView

from apps.students.models import Student

def student_report(request):
    # Retrieve the session ID from the request
    session_id = request.GET.get('session_id')

    # Filter students based on the selected session
    if session_id:
        students = ReportStudents.objects.filter(session_id=session_id)
    else:
        students = ReportStudents.objects.all()

    # Count the number of students
    student_count = students.count()

    # Count students by gender
    male_count = students.filter(student__gender='Male').count()
    female_count = students.filter(student__gender='Female').count()

    # Get all sessions for the dropdown
    sessions = Session.objects.all()

    context = {
        'students': students,
        'sessions': sessions,
        'student_count': student_count,
        'male_count': male_count,
        'female_count': female_count,
        'selected_session_id': session_id
    }
    return render(request, 'report_students_list.html', context)


def report_register(request):
    template_name = 'report_register.html'
    return render(request, template_name)

def report_stady(request):
    template_name = 'report_stady.html'
    return render(request, template_name)

def report_teacher(request):
    template_name = 'report_teacher.html'
    return render(request, template_name)

def report_notpay(request):
    template_name = 'report_notpay.html'
    return render(request, template_name)

def uplevel(request):
    template_name = 'uplevel.html'
    return render(request, template_name)
