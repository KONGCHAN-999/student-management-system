from django.urls import path
from apps.corecode import views

from .views import (
    ClassCreateView,
    ClassDeleteView,
    ClassListView,
    ClassUpdateView,
    CurrentSessionAndTermView,
    IndexView,
    SessionCreateView,
    SessionDeleteView,
    SessionListView,
    SessionUpdateView,
    SiteConfigView,
    SubjectCreateView,
    SubjectDeleteView,
    SubjectListView,
    SubjectUpdateView,
    TermCreateView,
    TermDeleteView,
    TermListView,
    TermUpdateView,
)

urlpatterns = [
    path("", IndexView.as_view(), name="home"),
    path("site-config", SiteConfigView.as_view(), name="configs"),
    path(
        "current-session/", CurrentSessionAndTermView.as_view(), name="current-session"
    ),
    path("session/list/", SessionListView.as_view(), name="sessions"),
    path("session/create/", SessionCreateView.as_view(), name="session-create"),
    path(
        "session/<int:pk>/update/",
        SessionUpdateView.as_view(),
        name="session-update",
    ),
    path(
        "session/<int:pk>/delete/",
        SessionDeleteView.as_view(),
        name="session-delete",
    ),
    path("term/list/", TermListView.as_view(), name="terms"),
    path("term/create/", TermCreateView.as_view(), name="term-create"),
    path("term/<int:pk>/update/", TermUpdateView.as_view(), name="term-update"),
    path("term/<int:pk>/delete/", TermDeleteView.as_view(), name="term-delete"),
    path("class/list/", ClassListView.as_view(), name="classes"),
    path("class/create/", ClassCreateView.as_view(), name="class-create"),
    path("class/<int:pk>/update/", ClassUpdateView.as_view(), name="class-update"),
    path("class/<int:pk>/delete/", ClassDeleteView.as_view(), name="class-delete"),
    path("subject/list/", SubjectListView.as_view(), name="subjects"),
    path("subject/create/", SubjectCreateView.as_view(), name="subject-create"),
    path(
        "subject/<int:pk>/update/",
        SubjectUpdateView.as_view(),
        name="subject-update",
    ),
    path(
        "subject/<int:pk>/delete/",
        SubjectDeleteView.as_view(),
        name="subject-delete",
    ),
    
    #Years link
    path('years/', views.YearListView.as_view(), name='year-list'),
    path('years/create/', views.YearCreateView.as_view(), name='year-create'),
    path('years/<int:pk>/update/', views.YearUpdateView.as_view(), name='year-update'),
    path('years/<int:pk>/delete/', views.YearDeleteView.as_view(), name='year-delete'),
    
    #Cost
    # path('costschool/', views.CostSchoolListView.as_view(), name='costschool-list'),
    # path('costschool/<int:pk>/', views.CostSchoolDetailView.as_view(), name='costschool-detail'),
    # path('costschool/create/', views.CostSchoolCreateView.as_view(), name='costschool-create'),
    # path('costschool/<int:pk>/update/', views.CostSchoolUpdateView.as_view(), name='costschool-update'),
    # path('costschool/<int:pk>/delete/', views.CostSchoolDeleteView.as_view(), name='costschool-delete'),
    
    path('costschools/', views.CostSchoolListView.as_view(), name='costschool-list'),
    path('costschool/<int:pk>/', views.CostSchoolDetailView.as_view(), name='costschool-detail'),
    path('costschool/create/', views.CostSchoolCreateView.as_view(), name='costschool-create'),
    path('costschool/<int:pk>/update/', views.CostSchoolUpdateView.as_view(), name='costschool-update'),
    path('costschool/<int:pk>/delete/', views.CostSchoolDeleteView.as_view(), name='costschool-delete'),
]
