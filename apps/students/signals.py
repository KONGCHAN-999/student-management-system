import csv
import os
from io import StringIO

from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from apps.corecode.models import StudentClass

from .models import Student, StudentBulkUpload


@receiver(post_save, sender=StudentBulkUpload)
def create_bulk_student(sender, created, instance, *args, **kwargs):
    if created:
        opened = StringIO(instance.csv_file.read().decode())
        reading = csv.DictReader(opened, delimiter=",")
        students = []
        for row in reading:
            if "studentname" in row and row["studentname"]:
                studentname = row["studentname"]
                studentsurname = row["studentsurname"] if "studentsurname" in row and row["studentsurname"] else ""
                age = row["age"] if "age" in row and row["age"] else ""
                gender = (row["gender"]).lower() if "gender" in row and row["gender"] else "male"
                tel = row["tel"] if "tel" in row and row["tel"] else ""
                village = row["village"] if "village" in row and row["village"] else ""
                district = row["district"] if "district" in row and row["district"] else ""
                country = row["country"] if "country" in row and row["country"] else ""
                ethnic = row["ethnic"] if "ethnic" in row and row["ethnic"] else ""
                email = row["email"] if "email" in row and row["email"] else ""
                date_of_birth = row["date_of_birth"] if "date_of_birth" in row and row["date_of_birth"] else timezone.now()

                check = Student.objects.filter(studentname=studentname, studentsurname=studentsurname).exists()
                if not check:
                    students.append(
                        Student(
                            studentname=studentname,
                            studentsurname=studentsurname,
                            age=age,
                            gender=gender,
                            tel=tel,
                            village=village,
                            district=district,
                            country=country,
                            ethnic=ethnic,
                            email=email,
                            date_of_birth=date_of_birth,
                        )
                    )

        Student.objects.bulk_create(students)
        instance.csv_file.close()
        instance.delete()


def _delete_file(path):
    """Deletes file from filesystem."""
    if os.path.isfile(path):
        os.remove(path)


@receiver(post_delete, sender=StudentBulkUpload)
def delete_csv_file(sender, instance, *args, **kwargs):
    if instance.csv_file:
        _delete_file(instance.csv_file.path)


@receiver(post_delete, sender=Student)
def delete_profile_image_on_delete(sender, instance, *args, **kwargs):
    if instance.profileimage:
        _delete_file(instance.profileimage.path)
