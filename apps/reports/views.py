from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import ReportStudents
from .forms import ReportStudentsForm  # We will create this form below

class ReportStudentsListView(View):
    def get(self, request):
        reports = ReportStudents.objects.all()
        return render(request, 'report_students_list.html', {'reports': reports})

class ReportStudentsCreateView(View):
    def get(self, request):
        form = ReportStudentsForm()
        return render(request, 'report_students_form.html', {'form': form})

    def post(self, request):
        form = ReportStudentsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('report_students_list')
        return render(request, 'report_students_form.html', {'form': form})

class ReportStudentsUpdateView(View):
    def get(self, request, pk):
        report = get_object_or_404(ReportStudents, pk=pk)
        form = ReportStudentsForm(instance=report)
        return render(request, 'report_students_form.html', {'form': form})

    def post(self, request, pk):
        report = get_object_or_404(ReportStudents, pk=pk)
        form = ReportStudentsForm(request.POST, instance=report)
        if form.is_valid():
            form.save()
            return redirect('report_students_list')
        return render(request, 'report_students_form.html', {'form': form})

class ReportStudentsDeleteView(View):
    def get(self, request, pk):
        report = get_object_or_404(ReportStudents, pk=pk)
        return render(request, 'report_students_confirm_delete.html', {'report': report})

    def post(self, request, pk):
        report = get_object_or_404(ReportStudents, pk=pk)
        report.delete()
        return redirect('report_students_list')
