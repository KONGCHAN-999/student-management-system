from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.corecode.models import (
    AcademicSession,
    AcademicTerm,
    StudentClass,
    Subject,
)
from apps.students.models import Student

from .models import Result


class CreateResultTest(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_user("teacher", password="pass12345")
        self.client.force_login(user)
        self.url = reverse("create-result")

        self.session = AcademicSession.objects.create(name="2099/2100", current=True)
        self.term = AcademicTerm.objects.create(name="Test Term", current=True)
        self.subject = Subject.objects.create(name="Maths")
        klass = StudentClass.objects.create(name="P1")
        self.s1 = Student.objects.create(
            registration_number="R1", surname="A", firstname="One", current_class=klass
        )
        self.s2 = Student.objects.create(
            registration_number="R2", surname="B", firstname="Two", current_class=klass
        )
        self.students = f"{self.s1.pk},{self.s2.pk}"

    def finish(self, **data):
        payload = {"finish": "True", "students": self.students}
        payload.update(data)
        return self.client.post(self.url, payload)

    def test_valid_submit_creates_results(self):
        response = self.finish(
            session=self.session.pk, term=self.term.pk, subjects=[self.subject.pk]
        )

        self.assertRedirects(response, reverse("edit-results"))
        self.assertEqual(Result.objects.count(), 2)

    def test_invalid_submit_shows_errors_and_keeps_students(self):
        # No subject selected: the form is invalid.
        response = self.finish(session=self.session.pk, term=self.term.pk)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "result/create_result_page2.html")
        self.assertTrue(response.context["form"].errors)
        self.assertIn("subjects", response.context["form"].errors)
        self.assertEqual(response.context["count"], 2)
        self.assertEqual(response.context["students"], self.students)
        self.assertEqual(Result.objects.count(), 0)

    def test_students_without_class_are_reported(self):
        self.s2.current_class = None
        self.s2.save()

        response = self.finish(
            session=self.session.pk, term=self.term.pk, subjects=[self.subject.pk]
        )

        self.assertEqual(Result.objects.count(), 1)
        messages = [str(m) for m in response.wsgi_request._messages]
        self.assertTrue(any("no class" in m for m in messages), messages)
