from django.urls import path
from apps.reports import views

urlpatterns = [
    # path('', views.ReportStudentsListView.as_view(), name='report_students_list'),
    # path('new/', views.ReportStudentsCreateView.as_view(), name='report_students_create'),
    # path('edit/<int:pk>/', views.ReportStudentsUpdateView.as_view(), name='report_students_update'),
    # path('delete/<int:pk>/', views.ReportStudentsDeleteView.as_view(), name='report_students_delete'),
    
    path('report_register/', views.report_register, name='report_register'),
    path('report_stady/', views.report_stady, name='report_stady'),
    path('student-report/', views.student_report, name='student-report'),
    path('report_teacher/', views.report_teacher, name='report_teacher'),
    path('report_notpay/', views.report_notpay, name='report_notpay'),
    path('uplevel/', views.uplevel, name='uplevel'),
]