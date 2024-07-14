from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from apps.students.models import Student
from .forms import RegisterStudentForm
from .forms import InvoiceItemFormset, InvoiceReceiptFormSet, Invoices
from .models import Invoice, InvoiceItem, Receipt, RegisterStudent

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