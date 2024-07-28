from django.contrib import admin

# Register your models here.
from .models import StudentRecord, Student, StudentRegister


admin.site.register(Student)
admin.site.register(StudentRecord)
admin.site.register(StudentRegister)