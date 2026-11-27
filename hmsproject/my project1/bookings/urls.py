"""URL configuration for bookings app."""
from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('list/', views.BookingListView.as_view(), name='list'),
    path('<int:pk>/', views.BookingDetailView.as_view(), name='detail'),
    path('pending/', views.PendingBookingsView.as_view(), name='pending'),
    path('create/', views.BookingCreateView.as_view(), name='create'),
]
