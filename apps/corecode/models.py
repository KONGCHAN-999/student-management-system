from django.db import models
from django.urls import reverse

# Create your models here.


class SiteConfig(models.Model):
    """Site Configurations"""

    key = models.SlugField()
    value = models.CharField(max_length=200)

    def __str__(self):
        return self.key


class AcademicSession(models.Model):
    """Academic Session"""

    name = models.CharField(max_length=200, unique=True)
    current = models.BooleanField(default=True)

    class Meta:
        ordering = ["-name"]

    def __str__(self):
        return self.name


class AcademicTerm(models.Model):
    """Academic Term"""

    name = models.CharField(max_length=255, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class Year(models.Model):
    name = models.CharField(max_length=125, unique=True)

    class Meta:
        verbose_name = "Year"
        ordering = ["name"]

    def __str__(self):
        return self.name

# class Subject(models.Model):
#     """Subject"""

#     name = models.CharField(max_length=200, unique=True)

#     class Meta:
#         ordering = ["name"]

#     def __str__(self):
#         return self.name

class Subject(models.Model):
    """Subject"""

    subjectcode = models.CharField(
        max_length=200,
        unique=True,
        verbose_name="Subject Code",
    )

    name = models.CharField(max_length=200, unique=True)

    year = models.ForeignKey(
        Year,
        on_delete=models.CASCADE,
        verbose_name="Year",
    )

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class Session(models.Model):
    """Session"""

    name = models.CharField(max_length=200, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

class StudentClass(models.Model):
    name = models.CharField(max_length=200, unique=True)
    contain = models.CharField(max_length=200, unique=True)
    
    year = models.ForeignKey(
        Year,
        on_delete=models.CASCADE,
        verbose_name="Year",
    )
    
    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    
    
class CostSchool(models.Model):
    cost_school_id = models.AutoField(primary_key=True)
    cost = models.CharField(max_length=255)
    academicSession = models.ForeignKey(
        AcademicSession, on_delete=models.CASCADE, verbose_name="AcademicSession"
    )
    year_level = models.ForeignKey(
        Year, on_delete=models.CASCADE, verbose_name="Year"
    )

    def __str__(self):
        return f"{self.cost} (Session: {self.academicSession}, Year Level: {self.year_level})"

    def get_absolute_url(self):
        return reverse('costschool-detail', kwargs={'pk': self.pk})
    

class CostSchool2(models.Model):
    cost = models.CharField(max_length=255)
    Session = models.ForeignKey(
        Session, on_delete=models.CASCADE, verbose_name="Session"
    )
    year = models.ForeignKey(
        Year, on_delete=models.CASCADE, verbose_name="Year"
    )

    class Meta:
        ordering = ["cost"]

    def __str__(self):
        return f"{self.cost}"
    