"""URL configuration for payments app."""
from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('list/', views.PaymentListView.as_view(), name='list'),
    path('<int:pk>/', views.PaymentDetailView.as_view(), name='detail'),
    path('pending/', views.PendingPaymentsView.as_view(), name='pending'),
    path('report/', views.payment_report, name='report'),
    path('create/', views.PaymentCreateView.as_view(), name='create'),
]
