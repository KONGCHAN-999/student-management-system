from django.urls import path
from apps.finance import views

urlpatterns = [
    path('register/new/', views.RegisterStudentCreateView.as_view(), name='register_student_create'),
    path('register/edit/<int:pk>/', views.RegisterStudentUpdateView.as_view(), name='register_student_update'),
    path('register/<int:pk>/delete/', views.RegisterStudentDeleteView.as_view(), name='register_student_delete'),
    
    path('payment/', views.PaymentListView.as_view(), name='payment_list'),
    
]
