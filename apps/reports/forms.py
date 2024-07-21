from django import forms
from .models import ReportStudents

class ReportStudentsForm(forms.ModelForm):
    class Meta:
        model = ReportStudents
        fields = ['student', 'session', 'term', 'student_class', 'year']
