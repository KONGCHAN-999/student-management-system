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


class Student(models.Model):
   
    GENDER_CHOICES = [("male", "ຊາຍ"), ("female", "ຍິງ")]
    
    studentcode = models.CharField(max_length=200, unique=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default="male")
    studentname = models.CharField(max_length=200)
    studentsurname = models.CharField(max_length=200)
    profileimage = models.ImageField(blank=True, upload_to="students/profile/")
    date_of_birth = models.DateField(default=timezone.now)
    age = models.CharField(max_length=50, blank=True)
    tel = models.CharField(max_length=100)
    email = models.CharField(max_length=50)
    ethnic = models.CharField(max_length=50)
    village = models.CharField(max_length=200)
    district = models.CharField(max_length=200)
    country = models.CharField(max_length=200)

    class Meta:
        ordering = ["studentname", "studentsurname"]

    def __str__(self):
        return f"{self.studentname} {self.studentsurname} )"

    def get_absolute_url(self):
        return reverse("student-detail", kwargs={"pk": self.pk})