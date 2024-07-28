from django import forms
from django.forms import modelformset_factory

from apps.corecode.models import Session, AcademicTerm, Subject
from .models import AbsenceRecord
from .models import Result

class CreateResults(forms.Form):
    session = forms.ModelChoiceField(queryset=Session.objects.all())
    term = forms.ModelChoiceField(queryset=AcademicTerm.objects.all())
    subjects = forms.ModelMultipleChoiceField(
        queryset=Subject.objects.all(), widget=forms.CheckboxSelectMultiple
    )


EditResults = modelformset_factory(
    Result, fields=("test_score", "exam_score"), extra=0, can_delete=True
)



class ResultForm(forms.ModelForm):
    class Meta:
        model = Result
        fields = ['student', 'session', 'term', 'current_class', 'subject', 'test_score', 'exam_score']
        

#Absence of Students
class AbsenceRecordForm(forms.ModelForm):
    class Meta:
        model = AbsenceRecord
        fields = ['student', 'student_class', 'subject', 'term', 'session', 'ms_amount', 'not_ms_amount']