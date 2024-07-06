from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone

from apps.corecode.models import StudentClass

class Student(models.Model):
   
    GENDER_CHOICES = [("male", "Male"), ("female", "Female")]
    
    studentname = models.CharField(max_length=200, unique=True)
    studentsurname = models.CharField(max_length=200)
    age = models.CharField(max_length=50, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default="male")
    tel = models.CharField(max_length=100)
    village = models.CharField(max_length=200)
    district = models.CharField(max_length=200)
    country = models.CharField(max_length=200)
    ethnic = models.CharField(max_length=50)
    email = models.CharField(max_length=50)
    date_of_birth = models.DateField(default=timezone.now)

    profileimage = models.ImageField(blank=True, upload_to="students/profile/")


    class Meta:
        ordering = ["studentsurname", "studentname"]

    def __str__(self):
        return f"{self.studentsurname} {self.studentname} )"

    def get_absolute_url(self):
        return reverse("student-detail", kwargs={"pk": self.pk})
 

class StudentBulkUpload(models.Model):
    date_uploaded = models.DateTimeField(auto_now=True)
    csv_file = models.FileField(upload_to="students/bulkupload/")
