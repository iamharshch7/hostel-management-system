"""Views for hostel app."""
from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Hostel, Room


class HostelListView(ListView):
    """View for listing all hostels."""
    model = Hostel
    template_name = 'hostel/hostel_list.html'
    context_object_name = 'hostels'
    paginate_by = 10


class HostelDetailView(DetailView):
    """View for hostel details."""
    model = Hostel
    template_name = 'hostel/hostel_detail.html'
    context_object_name = 'hostel'


class RoomListView(ListView):
    """View for listing all rooms."""
    model = Room
    template_name = 'hostel/room_list.html'
    context_object_name = 'rooms'
    paginate_by = 20


def room_availability(request):
    """View for checking room availability."""
    available_rooms = Room.objects.filter(status='available')
    context = {
        'available_rooms': available_rooms,
        'total_available': available_rooms.count(),
    }
    return render(request, 'hostel/room_availability.html', context)
