from django import forms


class StudentSearchForm(forms.Form):
    studentcode = forms.CharField(max_length=200, label="Student Code", widget=forms.TextInput(attrs={'id': 'studentcode-input'}))