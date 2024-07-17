from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import HttpResponseRedirect, redirect, render
from django.urls import reverse_lazy
from django.views.generic import ListView, TemplateView, View
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from django.views.generic import DetailView, ListView, CreateView, UpdateView, DeleteView
from .forms import (
    AcademicSessionForm,
    AcademicTermForm,
    CurrentSessionForm,
    SiteConfigForm,
    StudentClassForm,
    SubjectForm,
    YearForm,
)
from .models import (
    AcademicSession,
    AcademicTerm,
    SiteConfig,
    StudentClass,
    Subject,
    Year,
    CostSchool,
    Session,
    CostSchool2
)


class IndexView(LoginRequiredMixin, TemplateView):
    template_name = "index.html"


class SiteConfigView(LoginRequiredMixin, View):
    """Site Config View"""

    form_class = SiteConfigForm
    template_name = "corecode/siteconfig.html"

    def get(self, request, *args, **kwargs):
        formset = self.form_class(queryset=SiteConfig.objects.all())
        context = {"formset": formset}
        return render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        formset = self.form_class(request.POST)
        if formset.is_valid():
            formset.save()
            messages.success(request, "Configurations successfully updated")
        context = {"formset": formset, "title": "Configuration"}
        return render(request, self.template_name, context)


class SessionListView(LoginRequiredMixin, SuccessMessageMixin, ListView):
    model = AcademicSession
    template_name = "corecode/session_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = AcademicSessionForm()
        return context


class SessionCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = AcademicSession
    form_class = AcademicSessionForm
    template_name = "corecode/mgt_form.html"
    success_url = reverse_lazy("sessions")
    success_message = "New session successfully added"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Add new session"
        return context


class SessionUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = AcademicSession
    form_class = AcademicSessionForm
    success_url = reverse_lazy("sessions")
    success_message = "Session successfully updated."
    template_name = "corecode/mgt_form.html"

    def form_valid(self, form):
        obj = self.object
        if obj.current == False:
            terms = (
                AcademicSession.objects.filter(current=True)
                .exclude(name=obj.name)
                .exists()
            )
            if not terms:
                messages.warning(self.request, "You must set a session to current.")
                return redirect("session-list")
        return super().form_valid(form)


class SessionDeleteView(LoginRequiredMixin, DeleteView):
    model = AcademicSession
    success_url = reverse_lazy("sessions")
    template_name = "corecode/core_confirm_delete.html"
    success_message = "The session {} has been deleted with all its attached content"

    def delete(self, request, *args, **kwargs):
        obj = self.get_object()
        if obj.current == True:
            messages.warning(request, "Cannot delete session as it is set to current")
            return redirect("sessions")
        messages.success(self.request, self.success_message.format(obj.name))
        return super(SessionDeleteView, self).delete(request, *args, **kwargs)


class TermListView(LoginRequiredMixin, SuccessMessageMixin, ListView):
    model = AcademicTerm
    template_name = "trems/academic_term_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = SubjectForm()
        return context

class TermCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = AcademicTerm
    template_name = "trems/academic_term_form.html"
    success_url = reverse_lazy("academic_term_list")
    success_message = "ເພີ່ມຂໍ້ມູນພາກຮຽນສຳເລັດ"
    fields = '__all__'

class TermUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = AcademicTerm
    template_name = 'trems/term_update_form.html'  # Customize as needed
    success_message = "ອັບເດດຂໍ້ມູນພາກຮຽນສຳເລັດ"
    success_url = reverse_lazy('academic_term_list')
    fields = '__all__'

class TermDeleteView(LoginRequiredMixin, DeleteView):
    model = AcademicTerm
    success_url = reverse_lazy("academic_term_list")
    template_name = "trems/academic_term_confirm_delete.html"
    success_message = "ລົບຂໍ້ມູນພາກຮຽນສຳເລັດ"

    def delete(self, request, *args, **kwargs):
        obj = self.get_object()
        messages.success(self.request, self.success_message.format(obj.name))
        return super(TermDeleteView, self).delete(request, *args, **kwargs)



class SubjectListView(LoginRequiredMixin, SuccessMessageMixin, ListView):
    model = Subject
    template_name = "subjects/subject_list.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = SubjectForm()
        return context

class SubjectCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Subject
    template_name = "subjects/subject_form.html"
    success_url = reverse_lazy("subjects")
    success_message = "ເພີ່ມຂໍ້ມູນວິຊາສຳເລັດ"
    fields = '__all__'

class SubjectUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Subject
    template_name = 'subjects/subjects_update_form.html'  # Customize as needed
    success_message = "ອັບເດດຂໍ້ມູນວິຊາສຳເລັດ"
    success_url = reverse_lazy('subjects')
    fields = '__all__'

class SubjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Subject
    success_url = reverse_lazy("subjects")
    template_name = "subjects/subject_delete.html"
    success_message = "ລົບຂໍ້ມູນວິຊາສຳເລັດ"

    def delete(self, request, *args, **kwargs):
        obj = self.get_object()
        messages.success(self.request, self.success_message.format(obj.name))
        return super(SubjectDeleteView, self).delete(request, *args, **kwargs)


#Years
class YearListView(LoginRequiredMixin, ListView):
    model = Year
    template_name = 'years/year_list.html'
    context_object_name = 'years'

class YearCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Year
    fields = ['name']
    template_name = 'years/year_form.html'
    success_url = reverse_lazy('year-list')
    success_message = "ເພີ່ມຂໍ້ມູນຊັ້ນຮຽນສຳເລັດ"

class YearUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Year
    fields = ['name']
    template_name = 'years/year_update_form.html'
    success_url = reverse_lazy('year-list')
    success_message = "ອັບເດດຂໍ້ມູນຊັ້ນຮຽນສຳເລັດ"

class YearDeleteView(LoginRequiredMixin, DeleteView):
    model = Year
    template_name = 'years/year_confirm_delete.html'
    success_url = reverse_lazy('year-list')


#Session

class SessionListView(LoginRequiredMixin, SuccessMessageMixin, ListView):
    model = Session
    template_name = "sessions/session_list.html"
    context_object_name = 'sessions'
    fields = '__all__'

class SessionCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Session
    template_name = "sessions/session_form.html"
    success_url = reverse_lazy("sessions")
    success_message = "ເພີ່ມຂໍ້ມູນສົກຮຽນສຳເລັດ"
    fields = '__all__'

class SessionUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Session
    fields = '__all__'
    success_url = reverse_lazy("sessions")
    success_message = "ອັບເດດຂໍ້ມູນສົກຮຽນສຳເລັດ"
    template_name = "sessions/session_update_form.html"


class SessionDeleteView(LoginRequiredMixin, DeleteView):
    model = Session
    success_url = reverse_lazy("sessions")
    template_name = "sessions/session_confirm_delete.html"
    success_message = "ລົບຂໍ້ມູນສົກຮຽນສຳເລັດ"

    def delete(self, request, *args, **kwargs):
        obj = self.get_object()
        print(obj.name)
        messages.success(self.request, self.success_message.format(obj.name))
        return super(SessionDeleteView, self).delete(request, *args, **kwargs)




#Classes


class ClassListView(LoginRequiredMixin, SuccessMessageMixin, ListView):
    model = StudentClass
    template_name = "classes/class_list.html"
    context_object_name = 'classes'
    fields = '__all__'

class ClassCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = StudentClass
    template_name = "classes/class_form.html"
    success_url = reverse_lazy("classes")
    success_message = "ເພີ່ມຂໍ້ມູນຫ້ອງຮຽນສຳເລັດ"
    fields = '__all__'

class ClassUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = StudentClass
    fields = '__all__'
    success_url = reverse_lazy("classes")
    success_message = "ອັບເດດຂໍ້ມູນຫ້ອງຮຽນສຳເລັດ"
    template_name = "classes/class_update_form.html"


class ClassDeleteView(LoginRequiredMixin, DeleteView):
    model = StudentClass
    success_url = reverse_lazy("classes")
    template_name = "classes/class_delete.html"
    success_message = "ລົບຂໍ້ມູນຫ້ອງຮຽນສຳເລັດ"

    def delete(self, request, *args, **kwargs):
        obj = self.get_object()
        print(obj.name)
        messages.success(self.request, self.success_message.format(obj.name))
        return super(ClassDeleteView, self).delete(request, *args, **kwargs)



#Cost
class CostSchoolListView(ListView):
    model = CostSchool2
    template_name = 'costschool/costschool_list.html'
    context_object_name = 'costschools'
    fields = '__all__'

class CostSchoolCreateView(CreateView):
    model = CostSchool2
    fields = '__all__'
    template_name = 'costschool/costschool_form.html'
    success_message = "ເພີ່ມຂໍ້ມູນຄ່າຮຽນສຳເລັດ"
    success_url = reverse_lazy("costschool-list")
    fields = '__all__'
    
class CostSchoolUpdateView(UpdateView):
    model = CostSchool2
    template_name = 'costschool/costschool_update_form.html'
    success_message = "ອັບເດດຂໍ້ມູນຄ່າຮຽນສຳເລັດ"
    fields = '__all__'

class CostSchoolDeleteView(DeleteView):
    model = CostSchool2
    template_name = 'costschool/costschool_confirm_delete.html'
    success_url = reverse_lazy('costschool-list')