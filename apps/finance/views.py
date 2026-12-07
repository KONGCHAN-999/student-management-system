from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.http import JsonResponse
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.contrib.messages.views import SuccessMessageMixin
from apps.corecode.mixins import DeleteMessageMixin
from .forms import StudentSearchForm
from django.views.decorators.csrf import csrf_exempt
from apps.students.models import Student

from .forms import RegisterStudentForm
from .models import RegisterStudent, Payment

class RegisterStudentCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = RegisterStudent
    form_class = RegisterStudentForm
    template_name = 'registers/register_student_form.html'
    success_url = reverse_lazy('student_register_list')
    success_message = "ລົງທະບຽນສຳເລັດ"
    

class RegisterStudentDetailView(LoginRequiredMixin, DetailView):
    model = RegisterStudent
    template_name = 'registers/register_student_detail.html'
    context_object_name = 'register_student'

class RegisterStudentUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = RegisterStudent
    form_class = RegisterStudentForm
    template_name = 'registers/register_student_form.html'
    success_url = reverse_lazy('student_register_list')
    success_message = "ອັບເດດການລົງທະບຽນສຳເລັດ"

class RegisterStudentDeleteView(LoginRequiredMixin, DeleteMessageMixin, DeleteView):
    model = RegisterStudent
    template_name = 'registers/register_student_confirm_delete.html'
    success_url = reverse_lazy('student_register_list')
    success_message = "ລົບການລົງທະບຽນສຳເລັດ"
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
