"""Views for bookings app."""
from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from .models import Booking


class BookingListView(ListView):
    """View for listing all bookings."""
    model = Booking
    template_name = 'bookings/booking_list.html'
    context_object_name = 'bookings'
    paginate_by = 20
    


class BookingDetailView(DetailView):
    """View for booking details."""
    model = Booking
    template_name = 'bookings/booking_detail.html'
    context_object_name = 'booking'
    


class PendingBookingsView(ListView):
    """View for listing pending bookings."""
    model = Booking
    template_name = 'bookings/pending_bookings.html'
    context_object_name = 'bookings'
    queryset = Booking.objects.filter(status='pending')
    


class BookingCreateView(CreateView):
    """Create view for Booking."""
    model = Booking
    fields = ['student', 'room', 'check_in_date', 'duration_months', 'advance_paid', 'remarks']
    template_name = 'bookings/booking_form.html'
    success_url = reverse_lazy('bookings:list')
