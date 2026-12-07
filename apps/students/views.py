import csv

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.forms import widgets
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView, View
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.shortcuts import render, get_object_or_404, redirect
from .forms import StudentSearchForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from apps.corecode.mixins import DeleteMessageMixin

from apps.corecode.models import Session, AcademicTerm, Subject, StudentClass, Year, CostSchool2
from apps.result.models import Result
from .models import StudentRecord, StudentRegister
from .forms import StudentSearchForm
from django.views.decorators.csrf import csrf_exempt

from .models import Student, Teachers, StudentBulkUpload
from django.http import JsonResponse

class StudentListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = "students/student_list.html"

class StudentDetailView(LoginRequiredMixin, DetailView):
    model = Student
    template_name = "students/student_detail.html"

    def get_context_data(self, **kwargs):
        context = super(StudentDetailView, self).get_context_data(**kwargs)
        return context


class StudentCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Student
    fields = "__all__"
    success_message = "ບັນທືກຂໍ້ມູນນັກສືກສາສຳເລັດ"

    def get_form(self):
        """add date picker in forms"""
        form = super(StudentCreateView, self).get_form()
        form.fields["date_of_birth"].widget = widgets.DateInput(attrs={"type": "date"})
        return form
    
    def form_valid(self, form):
        studentcode = form.cleaned_data.get('studentcode')
        if Student.objects.filter(studentcode=studentcode).exists() and self.object.studentcode != studentcode:
            form.add_error('ລະຫັດນັກສືກສາຊ້ຳກັນ', 'ບໍ່ສາມາດເພີ່ມໄດ້')
            return self.form_invalid(form)
        return super().form_valid(form)
    

class StudentUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Student
    fields = "__all__"
    success_message = "ອັບເດດຂໍ້ມູນນັກສືກສາສຳເລັດ"
    template_name = 'students/student_form_update.html'

    def get_form(self):
        """Add custom widgets to form fields"""
        form = super(StudentUpdateView, self).get_form()
        form.fields["date_of_birth"].widget = widgets.DateInput(attrs={"type": "date"})
        return form

    def form_valid(self, form):
        studentcode = form.cleaned_data.get('studentcode')
        if Student.objects.filter(studentcode=studentcode).exists() and self.object.studentcode != studentcode:
            form.add_error('ລະຫັດນັກສືກສາຊ້ຳກັນ', 'ບໍ່ສາມາດອັບເດດໄດ້')
            return self.form_invalid(form)
        return super().form_valid(form)

class StudentDeleteView(LoginRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Student
    success_url = reverse_lazy("student-list")
    success_message = "ລົບຂໍ້ມູນນັກສຶກສາສຳເລັດ"


class StudentBulkUploadView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = StudentBulkUpload
    template_name = "students/students_upload.html"
    fields = ["csv_file"]
    success_url = "/student/list"
    success_message = "Successfully uploaded students"
    
    
class DownloadCSVView(LoginRequiredMixin, View):
    def get(self, request, *args, **kwargs):
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = 'attachment; filename="student_template.csv"'

        writer = csv.writer(response)
        writer.writerow(
            [
                "studentname",
                "studentsurname",
                "age",
                "gender",
                "tel",
                "village",
                "district",
                "country",
                "ethnic",
                "email",
                "date_of_birth",
            ]
        )

        return response

#Teachers
class TeacherListView(ListView):
    model = Teachers
    template_name = 'teachers/teacher_list.html'

class TeacherDetailView(DetailView):
    model = Teachers
    template_name = 'teachers/teacher_detail.html'

class TeacherCreateView(SuccessMessageMixin, CreateView):
    model = Teachers
    fields = '__all__'
    template_name = 'teachers/teacher_form.html'
    success_message = "ບັນທຶກຂໍ້ມູນອາຈານສຳເລັດ."

class TeacherUpdateView(SuccessMessageMixin, UpdateView):
    model = Teachers
    fields = '__all__'
    template_name = 'teachers/teacher_form.html'
    success_message = "ອັບເດດຂໍ້ມູນອາຈານສຳເລັດ."

class TeacherDeleteView(DeleteMessageMixin, DeleteView):
    model = Teachers
    template_name = 'teachers/teacher_confirm_delete.html'
    success_url = reverse_lazy('teacher-list')
    success_message = "ລົບຂໍ້ມູນອາຈານສຳເລັດ"
    
    
#report students

class ReportStudentsListView(LoginRequiredMixin, ListView):
    model = Student
    template_name = "reportstudents/report_students_list.html"
    context_object_name = "students"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_students'] = Student.objects.count()
        context['male_students'] = Student.objects.filter(gender='male').count()
        context['female_students'] = Student.objects.filter(gender='female').count()
        return context
    
    
# def search_student(request):
#     form = StudentSearchForm()
#     student = None

#     if 'studentcode' in request.GET:
#         form = StudentSearchForm(request.GET)
#         if form.is_valid():
#             studentcode = form.cleaned_data['studentcode']
#             try:
#                 student = Student.objects.get(studentcode=studentcode)
#             except Student.DoesNotExist:
#                 student = None

#     return render(request, 'students/search_student.html', {'form': form, 'student': student})


# def student_search(request):
#     if request.headers.get('x-requested-with') == 'XMLHttpRequest' and request.method == "GET":
#         studentcode = request.GET.get('studentcode', None)
#         if studentcode:
#             try:
#                 student = Student.objects.get(studentcode=studentcode)
#                 data = {
#                     'studentcode': student.studentcode,
#                     'studentname': student.studentname,
#                     'studentsurname': student.studentsurname,
#                     # Add other fields as needed
#                 }
#             except Student.DoesNotExist:
#                 data = {'error': 'Student not found'}
#             return JsonResponse(data)
#     else:
#         form = StudentSearchForm()
#         return render(request, 'students/search_student.html', {'form': form})



# For save new student in informations

class StudentRegisterListView(LoginRequiredMixin, ListView):
    model = StudentRegister
    template_name = 'registers/register_student_list.html'
    context_object_name = 'object_list'

def student_register_detail(request, pk):
    student_register = get_object_or_404(StudentRegister, pk=pk)
    return render(request, 'registers/student_register_detail.html', {'student_register': student_register})

@csrf_exempt
def student_search(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' and request.method == "GET":
        studentcode = request.GET.get('studentcode', None)
        if studentcode:
            try:
                student = Student.objects.get(studentcode=studentcode)
                data = {
                    'studentcode': student.studentcode,
                    'studentname': student.studentname,
                    'studentsurname': student.studentsurname,
                    # Add other fields as needed
                }
            except Student.DoesNotExist:
                data = {'error': 'Student not found'}
            return JsonResponse(data)
    elif request.method == "POST":
        studentcode = request.POST.get('studentcode')
        studentname = request.POST.get('studentname')
        studentsurname = request.POST.get('studentsurname')
        registercode = request.POST.get('registercode')
        term_id = request.POST.get('term')
        session_id = request.POST.get('session')
        class_for_id = request.POST.get('class_for')
        date_paid = request.POST.get('date_paid')
        year_id = request.POST.get('year')
        cost_id = request.POST.get('cost')
        status = request.POST.get('status')

        # Debug statements
        print("Received data:", request.POST)

        if all([studentcode, studentname, studentsurname, registercode, term_id, session_id, class_for_id, date_paid, year_id, cost_id, status]):
            term = get_object_or_404(AcademicTerm, id=term_id)
            session = get_object_or_404(Session, id=session_id)
            class_for = get_object_or_404(StudentClass, id=class_for_id)
            year = get_object_or_404(Year, id=year_id)
            cost = get_object_or_404(CostSchool2, id=cost_id)

            student_register = StudentRegister.objects.create(
                studentcode=studentcode,
                studentname=studentname,
                studentsurname=studentsurname,
                registercode=registercode,
                term=term,
                session=session,
                class_for=class_for,
                date_paid=date_paid,
                year=year,
                cost=cost,
                status=status
            )
            messages.success(request, "ລົງທະບຽນຮຽນສຳເລັດ")
            return JsonResponse({'redirect': student_register.get_absolute_url()})
        return JsonResponse({'error': 'ກະລຸນາປ້ອນຂໍ້ມູນໃຫ້ຄົບທຸກຊ່ອງ'})
    else:
        terms = AcademicTerm.objects.all()
        sessions = Session.objects.all()
        classes = StudentClass.objects.all()
        years = Year.objects.all()
        costs = CostSchool2.objects.all()
        form = StudentSearchForm()
        context = {
            'form': form,
            'terms': terms,
            'sessions': sessions,
            'classes': classes,
            'years': years,
            'costs': costs,
        }
        return render(request, 'registers/register_student_form.html', context)
    
    

@login_required
def dashboard(request):
    total_students = Student.objects.count()
    total_results = Result.objects.count()
    total_teachers = Teachers.objects.count()
    total_subject = Subject.objects.count()
    
    recent_results = Result.objects.select_related('student', 'session', 'term', 'subject').order_by('-id')[:10]
    
    context = {
        'total_students': total_students,
        'total_results': total_results,
        'total_teachers': total_teachers,
        'recent_results': recent_results,
        'total_subject': total_subject,
    }
    
    return render(request, 'dashboard.html', context)