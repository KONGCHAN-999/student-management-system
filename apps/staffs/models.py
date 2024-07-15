from django.core.validators import RegexValidator, EmailValidator
from django.db import models
from django.urls import reverse
from django.utils import timezone
from apps.students.models import Teacher


class Staff(models.Model):
    GENDER_CHOICES = [("male", "ຊາຍ"), ("female", "ຍິງ")]

    staffcode = models.CharField(max_length=200, unique=True)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    age = models.IntegerField()
    tel = models.CharField(max_length=100)
    email = models.EmailField(max_length=200, blank=True, validators=[EmailValidator(message="Enter a valid email address")])
    profileimage = models.ImageField(blank=True, upload_to="staff/profile/")
    date_of_birth = models.DateField(default=timezone.now)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, default="male")
    village = models.CharField(max_length=200)
    district = models.CharField(max_length=200)
    country = models.CharField(max_length=200)
    ethnic = models.CharField(max_length=50)

    class Meta:
        ordering = ["first_name", "last_name"]
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse("staff-detail", kwargs={"pk": self.pk})
