from django.contrib.messages.views import SuccessMessageMixin
from django.forms import widgets
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView
from django.views.generic.edit import CreateView, DeleteView, UpdateView

from apps.corecode.mixins import DeleteMessageMixin

from .models import Staff

class StaffListView(LoginRequiredMixin, ListView):
    model = Staff
    template_name = 'staffs/staff_list.html'  # Customize as needed

class StaffDetailView(LoginRequiredMixin, DetailView):
    model = Staff
    template_name = 'staffs/staff_detail.html'  # Customize as needed

class StaffCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Staff
    template_name = 'staffs/staff_form.html'  # Customize as needed
    success_message = "ບັນທືກຂໍ້ມູນພະນັກງານສາສຳເລັດ"
    fields = '__all__'

class StaffUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Staff
    template_name = 'staffs/staff_form.html'  # Customize as needed
    success_message = "ອັບເດດຂໍ້ມູນພະນັກງານສຳເລັດ"
    fields = '__all__'

class StaffDeleteView(LoginRequiredMixin, DeleteMessageMixin, DeleteView):
    model = Staff
    template_name = 'staffs/staff_confirm_delete.html'  # Customize as needed
    success_url = reverse_lazy('staff-list')
    success_message = "ລົບຂໍ້ມູນພະນັກງານສຳເລັດ"