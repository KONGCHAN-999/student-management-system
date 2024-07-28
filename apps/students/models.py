from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.core.validators import RegexValidator, EmailValidator
from apps.corecode.models import StudentClass
from apps.corecode.models import Session, AcademicTerm, StudentClass, Year, CostSchool2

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
        return f"{self.studentname} {self.studentsurname}"

    def get_absolute_url(self):
        return reverse("student-detail", kwargs={"pk": self.pk})
    
    @classmethod
    def count_students(cls):
        return cls.objects.count()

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
    

class Teachers(models.Model):
   
    GENDER_CHOICES = [("male", "ຊາຍ"), ("female", "ຍິງ")]
    
    teachercode = models.CharField(max_length=200, unique=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default="male")
    teachername = models.CharField(max_length=200)
    teachersurname = models.CharField(max_length=200)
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
        ordering = ["teachername", "teachersurname"]

    def __str__(self):
        return f"{self.teachername} {self.teachersurname} )"

    def get_absolute_url(self):
        return reverse("teacher-detail", kwargs={"pk": self.pk})


class StudentRecord(models.Model):
    studentcode = models.CharField(max_length=200, unique=True)
    studentname = models.CharField(max_length=200)
    studentsurname = models.CharField(max_length=200)
    search_time = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"{self.studentname} {self.studentsurname} - {self.studentcode}"
    
class StudentRegister(models.Model):
    studentcode = models.CharField(max_length=200, unique=True)
    studentname = models.CharField(max_length=200)
    studentsurname = models.CharField(max_length=200)
    search_time = models.DateTimeField(default=timezone.now)
    registercode = models.CharField(max_length=200, unique=True)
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
    
    def __str__(self):
        return f"{self.studentname} {self.studentsurname} - {self.studentcode}"
    
    def get_absolute_url(self):
        return reverse('student_register_detail', kwargs={'pk': self.pk})