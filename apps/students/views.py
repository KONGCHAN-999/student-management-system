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

from .models import StudentRecord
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

class StudentDeleteView(LoginRequiredMixin, DeleteView):
    model = Student
    success_url = reverse_lazy("student-list")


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

class TeacherDeleteView(DeleteView):
    model = Teachers
    template_name = 'teachers/teacher_confirm_delete.html'
    success_url = reverse_lazy('teacher-list')
    
    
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
    elif request.headers.get('x-requested-with') == 'XMLHttpRequest' and request.method == "POST":
        studentcode = request.POST.get('studentcode', None)
        studentname = request.POST.get('studentname', None)
        studentsurname = request.POST.get('studentsurname', None)
        # Add other fields as needed
        if studentcode and studentname and studentsurname:
            StudentRecord.objects.create(
                studentcode=studentcode,
                studentname=studentname,
                studentsurname=studentsurname
                # Add other fields as needed
            )
            return JsonResponse({'success': 'Student data saved successfully'})
        return JsonResponse({'error': 'Failed to save student data'})
    else:
        form = StudentSearchForm()
        return render(request, 'students/search_student.html', {'form': form})