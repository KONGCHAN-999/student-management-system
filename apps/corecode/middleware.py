from django.conf import settings
from django.contrib.auth.views import redirect_to_login
from django.http import JsonResponse
from django.shortcuts import resolve_url

from .models import AcademicSession


class SiteWideConfigs:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        current_session = AcademicSession.objects.filter(current=True).first()

        request.current_session = current_session

        response = self.get_response(request)

        return response


class LoginRequiredMiddleware:
    """Every page needs a signed-in user, except the paths listed below.

    Exempt:
      - /accounts/  login, password reset (Django auth URLs)
      - /admin/     has its own login page
      - STATIC_URL  CSS/JS/images the login page needs
    Media files (student photos) stay protected.
    Extra exemptions can be added with settings.LOGIN_EXEMPT_PREFIXES.
    """

    def __init__(self, get_response):
        self.get_response = get_response
        self.exempt = tuple(
            p for p in (
                "/accounts/",
                "/admin/",
                settings.STATIC_URL if settings.STATIC_URL.startswith("/") else "/" + settings.STATIC_URL,
                *getattr(settings, "LOGIN_EXEMPT_PREFIXES", ()),
            ) if p
        )

    def __call__(self, request):
        if not request.user.is_authenticated and not request.path.startswith(self.exempt):
            if request.headers.get("x-requested-with") == "XMLHttpRequest":
                return JsonResponse({"error": "ກະລຸນາເຂົ້າສູ່ລະບົບກ່ອນ"}, status=401)
            return redirect_to_login(request.get_full_path(), resolve_url(settings.LOGIN_URL))
        return self.get_response(request)
