from .models import AcademicSession, AcademicTerm, SiteConfig


def site_defaults(request):
    current_session = AcademicSession.objects.filter(current=True).first()
    vals = SiteConfig.objects.all()
    contexts = {
        "current_session": current_session,
    }
    for val in vals:
        contexts[val.key] = val.value

    return contexts
