"""URL configuration for students app."""
from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('list/', views.StudentListView.as_view(), name='list'),
    path('<int:pk>/', views.StudentDetailView.as_view(), name='detail'),
    path('verification/', views.StudentVerificationView.as_view(), name='verification'),
]
