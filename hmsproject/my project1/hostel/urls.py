"""URL configuration for hostel app."""
from django.urls import path
from . import views

app_name = 'hostel'

urlpatterns = [
    path('list/', views.HostelListView.as_view(), name='list'),
    path('<int:pk>/', views.HostelDetailView.as_view(), name='detail'),
    path('rooms/', views.RoomListView.as_view(), name='rooms'),
    path('rooms/availability/', views.room_availability, name='availability'),
]
