from django.core.validators import RegexValidator, EmailValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone
from apps.students.models import Teacher


class Staff(models.Model):
    STATUS_CHOICES = [("active", "Active"), ("inactive", "Inactive")]
    GENDER_CHOICES = [("male", "Male"), ("female", "Female")]

    current_status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default="male")
    village = models.CharField(max_length=200, blank=True)
    district = models.CharField(max_length=200, blank=True)
    province = models.CharField(max_length=200, blank=True)
    ethnic = models.CharField(max_length=50)
    email = models.EmailField(max_length=200, blank=True, validators=[EmailValidator(message="Enter a valid email address")])
    profile_image = models.ImageField(blank=True, upload_to="staff/profile/")
    date_of_birth = models.DateField(default=timezone.now)
    date_of_admission = models.DateField(default=timezone.now)

    phone_regex = RegexValidator(
        regex=r"^[0-9]{10,15}$",
        message="Entered mobile number isn't in the right format!"
    )
    mobile_number = models.CharField(
        validators=[phone_regex], max_length=15, blank=True
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse("staff-detail", kwargs={"pk": self.pk})


# class User(models.Model):
#     STATUS_CHOICES = [("active", "Active"), ("inactive", "Inactive")]
    
#     current_status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="active")
#     teacher = models.ForeignKey(
#         Teacher, on_delete=models.CASCADE, verbose_name="teacher"
#     )
#     name = models.CharField(max_length=200)
#     password = models.CharField(max_length=200)

