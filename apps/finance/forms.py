from django.forms import inlineformset_factory, modelformset_factory
from django import forms
from .models import RegisterStudent

class RegisterStudentForm(forms.ModelForm):
    class Meta:
        model = RegisterStudent
        fields = [
            'registercode', 'studentcode', 'student', 'term', 'session',
            'class_for', 'date_paid', 'year', 'cost', 'status'
        ]
