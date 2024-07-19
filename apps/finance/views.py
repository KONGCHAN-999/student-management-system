from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.http import JsonResponse
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from apps.students.models import Student
from .forms import RegisterStudentForm
from .models import RegisterStudent, Payment

class RegisterStudentListView(LoginRequiredMixin, ListView):
    model = RegisterStudent
    template_name = 'registers/register_student_list.html'
    context_object_name = 'object_list'
    

class RegisterStudentCreateView(LoginRequiredMixin, CreateView):
    model = RegisterStudent
    form_class = RegisterStudentForm
    template_name = 'registers/register_student_form.html'
    success_url = reverse_lazy('register_student_list')
    

class RegisterStudentDetailView(LoginRequiredMixin, DetailView):
    model = RegisterStudent
    template_name = 'registers/register_student_detail.html'
    context_object_name = 'register_student'

class RegisterStudentUpdateView(LoginRequiredMixin, UpdateView):
    model = RegisterStudent
    form_class = RegisterStudentForm
    template_name = 'registers/register_student_form.html'
    success_url = reverse_lazy('register_student_list')

class RegisterStudentDeleteView(DeleteView):
    model = RegisterStudent
    template_name = 'registers/register_student_confirm_delete.html'
    success_url = reverse_lazy('register_student_list')
    context_object_name = 'register_student'
    
    
class PaymentListView(ListView):
    model = Payment
    template_name = 'payments/payment_list.html' 
    context_object_name = 'payments' 

# class PaymentCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
#     model = RegisterStudent
#     template_name = 'registers/register_student_form.html'
#     success_url = reverse_lazy('register_student_list')
#     success_message = "ບັນທືກຂໍ້ມູນສຳເລັດ"



def get_student_data(request):
    studentcode = request.GET.get('studentcode', None)
    if studentcode:
        try:
            student = Student.objects.get(studentcode=studentcode)
            data = {
                'studentname': student.studentname,
            }
            return JsonResponse(data)
        except Student.DoesNotExist:
            return JsonResponse({'error': 'Student not found'}, status=404)
    return JsonResponse({'error': 'No student code provided'}, status=400)


from django.http import JsonResponse
from .models import Student

def get_student(request):
    student_code = request.GET.get('studentcode')
    if student_code:
        try:
            student = Student.objects.get(studentcode=student_code)
            data = {
                'gender': student.gender,
                'studentname': student.studentname,
                'studentsurname': student.studentsurname,
                'date_of_birth': student.date_of_birth,
                'age': student.age,
                'tel': student.tel,
                'email': student.email,
                'ethnic': student.ethnic,
                'village': student.village,
                'district': student.district,
                'country': student.country,
            }
            return JsonResponse(data)
        except Student.DoesNotExist:
            return JsonResponse({'error': 'Student not found'}, status=404)
    return JsonResponse({'error': 'Invalid request'}, status=400)
