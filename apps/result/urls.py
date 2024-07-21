from django.urls import path
from apps.result import views
from .views import ResultListView, create_result, edit_results

urlpatterns = [
    path("create/", create_result, name="create-result"),
    path("edit-results/", edit_results, name="edit-results"),
    path("view/all", ResultListView.as_view(), name="view-results"),
    
    
    path('', views.AbsenceRecordListView.as_view(), name='absence_record_list'),
    path('new/', views.AbsenceRecordCreateView.as_view(), name='absence_record_create'),
    path('edit/<int:pk>/', views.AbsenceRecordUpdateView.as_view(), name='absence_record_update'),
    path('delete/<int:pk>/', views.AbsenceRecordDeleteView.as_view(), name='absence_record_delete'),
]
