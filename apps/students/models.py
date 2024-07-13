from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.core.validators import RegexValidator, EmailValidator
from apps.corecode.models import StudentClass

class Student(models.Model):
   
    GENDER_CHOICES = [("male", "Male"), ("female", "Female")]
    
    studentcode = models.CharField(max_length=200)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default="male")
    studentname = models.CharField(max_length=200, unique=True)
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
    current_class = models.ForeignKey(
        StudentClass, on_delete=models.SET_NULL, blank=True, null=True
    )

    class Meta:
        ordering = ["studentsurname", "studentname"]

    def __str__(self):
        return f"{self.studentsurname} {self.studentname} )"

    def get_absolute_url(self):
        return reverse("student-detail", kwargs={"pk": self.pk})
 

class StudentBulkUpload(models.Model):
    date_uploaded = models.DateTimeField(auto_now=True)
    csv_file = models.FileField(upload_to="students/bulkupload/")


class Teacher(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]

    tch_gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    tch_name = models.CharField(max_length=125)
    tch_surname = models.CharField(max_length=125)
    tch_image = models.ImageField(upload_to='teachers/images/')
    tch_birthday = models.DateField()
    tch_tel = models.CharField(max_length=125, validators=[
        RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed.")
    ])
    tch_email = models.EmailField(max_length=255, validators=[EmailValidator(message="Enter a valid email address")])
    tch_ethnic = models.CharField(max_length=125)
    tch_religion = models.CharField(max_length=125)

    def __str__(self):
        return f"{self.tch_name} {self.tch_surname}"

    def get_absolute_url(self):
        return reverse('teacher-detail', kwargs={'pk': self.pk})