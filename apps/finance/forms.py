from django.forms import inlineformset_factory, modelformset_factory

from .models import Invoice, InvoiceItem, Receipt
from django import forms
from .models import RegisterStudent


InvoiceItemFormset = inlineformset_factory(
    Invoice, InvoiceItem, fields=["description", "amount"], extra=1, can_delete=True
)

InvoiceReceiptFormSet = inlineformset_factory(
    Invoice,
    Receipt,
    fields=("amount_paid", "date_paid", "comment"),
    extra=0,
    can_delete=True,
)

Invoices = modelformset_factory(Invoice, exclude=(), extra=4)

class RegisterStudentForm(forms.ModelForm):
    class Meta:
        model = RegisterStudent
        fields = [
            'registercode', 'studentcode', 'student', 'term', 'session',
            'class_for', 'date_paid', 'year', 'cost', 'status'
        ]