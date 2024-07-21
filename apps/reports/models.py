from django.db import models
from apps.students.models import Student
from apps.corecode.models import (
    AcademicTerm,
    StudentClass,
    Year,
    Session,
)
# Create your models here.

class ReportStudents(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    term = models.ForeignKey(AcademicTerm, on_delete=models.CASCADE)
    student_class = models.ForeignKey(StudentClass, on_delete=models.CASCADE)
    year = models.ForeignKey(Year, on_delete=models.CASCADE)
    