"""Admin configuration for bookings app."""
from django.contrib import admin
from .models import Booking, BookingHistory


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """Admin for Booking model."""
    list_display = ['student', 'room', 'status', 'check_in_date', 'check_out_date', 'total_rent']
    list_filter = ['status', 'check_in_date', 'room__hostel']
    search_fields = ['student__roll_number', 'room__room_number']
    fieldsets = (
        ('Booking Details', {
            'fields': ('student', 'room', 'status')
        }),
        ('Dates', {
            'fields': ('check_in_date', 'check_out_date', 'duration_months')
        }),
        ('Financial', {
            'fields': ('total_rent', 'advance_paid')
        }),
        ('Approval', {
            'fields': ('approval_date', 'approved_by', 'remarks')
        }),
    )
    readonly_fields = ['booking_date', 'created_at', 'updated_at']


@admin.register(BookingHistory)
class BookingHistoryAdmin(admin.ModelAdmin):
    """Admin for BookingHistory model."""
    list_display = ['booking', 'action', 'changed_by', 'change_date']
    list_filter = ['action', 'change_date']
    search_fields = ['booking__student__roll_number']
    readonly_fields = ['change_date']
