from django.urls import path
from apps.students import views

urlpatterns = [
    path('students/', views.StudentListView.as_view(), name='student-list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    path('students/create/', views.StudentCreateView.as_view(), name='student-create'),
    path('students/<int:pk>/update/', views.StudentUpdateView.as_view(), name='student-update'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student-delete'),
    path('students/upload/', views.StudentBulkUploadView.as_view(), name='student-upload'),
    path('students/download-template/', views.DownloadCSVView.as_view(), name='download-csv'),
    #Teacher link
    path('teachers/', views.TeacherListView.as_view(), name='teacher-list'),
    path('teachers/<int:pk>/', views.TeacherDetailView.as_view(), name='teacher-detail'),
    path('teachers/create/', views.TeacherCreateView.as_view(), name='teacher-create'),
    path('teachers/<int:pk>/update/', views.TeacherUpdateView.as_view(), name='teacher-update'),
    path('teachers/<int:pk>/delete/', views.TeacherDeleteView.as_view(), name='teacher-delete'),
    #report students
    path('reportstudents/', views.ReportStudentsListView.as_view(), name='report_students_list'),
    
    # path('search/', views.search_student, name='search-student'),
    path('register/', views.StudentRegisterListView.as_view(), name='student_register_list'),
    path('student-register/<int:pk>/', views.student_register_detail, name='student_register_detail'),
    path('student-search/', views.student_search, name='student_search'),
    
    path('dashboard/', views.dashboard, name='dashboard'),
]
