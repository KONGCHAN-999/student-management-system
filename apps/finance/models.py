from django.db import models
from django.urls import reverse
from django.utils import timezone

from apps.corecode.models import Session, AcademicTerm, StudentClass, Year, CostSchool2
from apps.students.models import Student

class RegisterStudent(models.Model):
    registercode = models.CharField(max_length=200, unique=True)
    studentcode = models.CharField(max_length=200, unique=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    term = models.ForeignKey(AcademicTerm, on_delete=models.CASCADE)
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    class_for = models.ForeignKey(StudentClass, on_delete=models.CASCADE)
    date_paid = models.DateField(default=timezone.now)    
    year = models.ForeignKey(Year, on_delete=models.CASCADE)
    cost = models.ForeignKey(CostSchool2, on_delete=models.CASCADE)
    
    status = models.CharField(
        max_length=20,
        choices=[("active", "ຈ່າຍແລ້ວ"), ("closed", "ຍັງບໍ່ຈ່າຍ")],
        default="active",
    )

    class Meta:
        ordering = ["registercode", "student"]

    def __str__(self):
        return f"{self.registercode}"


class Payment(models.Model):
    registercode = models.CharField(max_length=200, unique=True)
    date_paid = models.DateField(default=timezone.now)    
    cost = models.ForeignKey(CostSchool2, on_delete=models.CASCADE)
    paied = models.CharField(max_length=255, unique=True)
    paynotyet = models.CharField(max_length=255, unique=True)
    
    status = models.CharField(
        max_length=20,
        choices=[("active", "ຈ່າຍແລ້ວ"), ("closed", "ຍັງບໍ່ຈ່າຍ")],
        default="active",
    )
    
    class Meta:
        ordering = ["registercode"]

    def __str__(self):
        return f"{self.registercode}"


class YourModel(models.Model):
    field_name = models.CharField(max_length=100, unique=True)  # Adjust field_name and max_length as needed
    related_field = models.CharField(max_length=100)  # Adjust related_field and max_length as needed

    def __str__(self):
        return self.field_name