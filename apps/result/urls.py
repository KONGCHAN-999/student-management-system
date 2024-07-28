from django.urls import path
from apps.result import views

urlpatterns = [
    path("create/", views.create_result, name="create-result"),
    # path("edit-results/", edit_results, name="edit-results"),
    # path("view/all", views.ResultListView.as_view(), name="view-results"),
    
    # path('student/<int:student_id>/results/', views.student_results, name='student_results'),
    path('student-results/', views.student_results, name='student_results'),
    path('create-result/', views.create_result, name='create_result'),
    path('result/<int:pk>/update/', views.update_result, name='update_result'),
    path('result/<int:pk>/delete/', views.delete_result, name='delete_result'),
    
    path('', views.AbsenceRecordListView.as_view(), name='absence_record_list'),
    path('new/', views.AbsenceRecordCreateView.as_view(), name='absence_record_create'),
    path('edit/<int:pk>/', views.AbsenceRecordUpdateView.as_view(), name='absence_record_update'),
    path('delete/<int:pk>/', views.AbsenceRecordDeleteView.as_view(), name='absence_record_delete'),
]
