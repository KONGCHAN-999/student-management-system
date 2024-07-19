from django.urls import path
from apps.finance import views

urlpatterns = [
    path('register/', views.RegisterStudentListView.as_view(), name='register_student_list'),
    path('register/new/', views.RegisterStudentCreateView.as_view(), name='register_student_create'),
    path('register/<int:pk>/', views.RegisterStudentDetailView.as_view(), name='register_student_detail'),
    path('register/edit/<int:pk>/', views.RegisterStudentUpdateView.as_view(), name='register_student_update'),
    path('register/<int:pk>/delete/', views.RegisterStudentDeleteView.as_view(), name='register_student_delete'),
    
    path('get_student_data/',  views.get_student_data, name='get_student_data'),
    path('payment/', views.PaymentListView.as_view(), name='payment_list'),
    # path('payment/add/', views.RegisterStudentCreateView.as_view(), name='register_student_create'),
    path('get_student/', views.get_student, name='get_student'),

]
