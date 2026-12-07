from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render, get_object_or_404
from django.views.generic import DetailView, ListView, View

from apps.students.models import Student
from apps.corecode.models import AcademicTerm

from .forms import CreateResults, EditResults
from .models import Result
from .models import AbsenceRecord
from .forms import AbsenceRecordForm  # We will create this form below
from .forms import ResultForm



@login_required
def create_result(request):
    students = Student.objects.all()
    if request.method == "POST":

        # after visiting the second page
        if "finish" in request.POST:
            form = CreateResults(request.POST)
            if form.is_valid():
                subjects = form.cleaned_data["subjects"]
                session = form.cleaned_data["session"]
                term = form.cleaned_data["term"]
                students = request.POST["students"]
                results = []
                for student in students.split(","):
                    stu = Student.objects.get(pk=student)
                    if stu.current_class:
                        for subject in subjects:
                            check = Result.objects.filter(
                                session=session,
                                term=term,
                                current_class=stu.current_class,
                                subject=subject,
                                student=stu,
                            ).first()
                            if not check:
                                results.append(
                                    Result(
                                        session=session,
                                        term=term,
                                        current_class=stu.current_class,
                                        subject=subject,
                                        student=stu,
                                    )
                                )

                Result.objects.bulk_create(results)
                return redirect("edit-results")

        # after choosing students
        id_list = request.POST.getlist("students")
        if id_list:
            form = CreateResults(
                initial={
                    "session": request.current_session,
                    "term": request.current_term,
                }
            )
            studentlist = ",".join(id_list)
            return render(
                request,
                "result/create_result_page2.html",
                {"students": studentlist, "form": form, "count": len(id_list)},
            )
        else:
            messages.warning(request, "You didnt select any student.")
    return render(request, "result/create_result.html", {"students": students})


# @login_required
# def edit_results(request):
#     if request.method == "POST":
#         form = EditResults(request.POST)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Results successfully updated")
#             return redirect("edit-results")
#     else:
#         results = Result.objects.filter(
#             session=request.current_session, term=request.AcademicTerm
#         )
#         form = EditResults(queryset=results)
#     return render(request, "result/edit_results.html", {"formset": form})



def create_result(request):
    if request.method == 'POST':
        form = ResultForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "ບັນທຶກຄະແນນສຳເລັດ")
            return redirect('student_results')  # Redirect to the results page after saving
    else:
        form = ResultForm()
    
    return render(request, 'result/create_result.html', {'form': form})

def student_results(request):
    results = Result.objects.all()
    results_dict = {}
    for result in results:
        if result.student not in results_dict:
            results_dict[result.student] = {
                'student': result.student,
                'subjects': [],
            }
        results_dict[result.student]['subjects'].append(result)
    return render(request, 'result/student_results.html', {'results': results_dict})

def update_result(request, pk):
    result = get_object_or_404(Result, pk=pk)
    if request.method == 'POST':
        form = ResultForm(request.POST, instance=result)
        if form.is_valid():
            form.save()
            messages.success(request, "ອັບເດດຄະແນນສຳເລັດ")
            return redirect('student_results')
    else:
        form = ResultForm(instance=result)
    return render(request, 'result/update_result.html', {'form': form})

def delete_result(request, pk):
    result = get_object_or_404(Result, pk=pk)
    if request.method == 'POST':
        result.delete()
        messages.success(request, "ລົບຄະແນນສຳເລັດ")
        return redirect('student_results')
    return render(request, 'result/delete_result.html', {'result': result})


#Absence of Students

class AbsenceRecordListView(View):
    def get(self, request):
        records = AbsenceRecord.objects.all()
        return render(request, 'absences/absence_record_list.html', {'records': records})

class AbsenceRecordCreateView(View):
    def get(self, request):
        form = AbsenceRecordForm()
        return render(request, 'absences/absence_record_form.html', {'form': form})

    def post(self, request):
        form = AbsenceRecordForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "ບັນທຶກການຂາດຮຽນສຳເລັດ")
            return redirect('absence_record_list')
        return render(request, 'absences/absence_record_form.html', {'form': form})

class AbsenceRecordUpdateView(View):
    def get(self, request, pk):
        record = get_object_or_404(AbsenceRecord, pk=pk)
        form = AbsenceRecordForm(instance=record)
        return render(request, 'absences/absence_record_form.html', {'form': form})

    def post(self, request, pk):
        record = get_object_or_404(AbsenceRecord, pk=pk)
        form = AbsenceRecordForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, "ອັບເດດການຂາດຮຽນສຳເລັດ")
            return redirect('absence_record_list')
        return render(request, 'absences/absence_record_form.html', {'form': form})

class AbsenceRecordDeleteView(View):
    def get(self, request, pk):
        record = get_object_or_404(AbsenceRecord, pk=pk)
        return render(request, 'absences/absence_record_confirm_delete.html', {'record': record})

    def post(self, request, pk):
        record = get_object_or_404(AbsenceRecord, pk=pk)
        record.delete()
        messages.success(request, "ລົບການຂາດຮຽນສຳເລັດ")
        return redirect('absence_record_list')
