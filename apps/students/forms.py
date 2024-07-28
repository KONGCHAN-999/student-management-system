from django import forms

from .models import StudentRegister

class StudentSearchForm(forms.Form):
    studentcode = forms.CharField(max_length=200, label="Student Code", widget=forms.TextInput(attrs={'id': 'studentcode-input'}))
    
    
class RegisterStudentForm(forms.ModelForm):
    class Meta:
        model = StudentRegister
        fields = [
            'registercode', 'studentcode', 'term', 'session',
            'class_for', 'date_paid', 'year', 'cost', 'status'
        ]
