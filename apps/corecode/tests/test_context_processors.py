from django.test import RequestFactory, TestCase

from apps.corecode.context_processors import site_defaults
from apps.corecode.models import AcademicSession, AcademicTerm


class SiteDefaultsTest(TestCase):
    def setUp(self):
        self.request = RequestFactory().get("/")

    def test_no_current_session_or_term_does_not_crash(self):
        AcademicSession.objects.all().delete()
        AcademicTerm.objects.all().delete()

        context = site_defaults(self.request)

        self.assertEqual(context["current_session"], "")
        self.assertEqual(context["current_term"], "")

    def test_returns_current_session_and_term_names(self):
        AcademicSession.objects.update(current=False)
        AcademicTerm.objects.update(current=False)
        AcademicSession.objects.create(name="2024/2025", current=True)
        AcademicTerm.objects.create(name="Term 1", current=True)

        context = site_defaults(self.request)

        self.assertEqual(context["current_session"], "2024/2025")
        self.assertEqual(context["current_term"], "Term 1")
