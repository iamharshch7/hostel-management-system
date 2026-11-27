"""Admin configuration for hostel app."""
from django.contrib import admin
from .models import Hostel, Room, RoomType


@admin.register(Hostel)
class HostelAdmin(admin.ModelAdmin):
    """Admin for Hostel model."""
    list_display = ['name', 'city', 'warden_name', 'phone', 'total_rooms', 'established_year']
    list_filter = ['city', 'state', 'established_year']
    search_fields = ['name', 'email', 'phone', 'warden_name']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'address', 'city', 'state', 'postal_code')
        }),
        ('Contact Details', {
            'fields': ('phone', 'email')
        }),
        ('Management', {
            'fields': ('warden_name', 'total_rooms', 'established_year')
        }),
        ('Description', {
            'fields': ('description',)
        }),
    )


@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    """Admin for RoomType model."""
    list_display = ['name', 'capacity']


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    """Admin for Room model."""
    list_display = ['room_number', 'hostel', 'room_type', 'floor', 'status', 'rent_per_month', 'current_occupants']
    list_filter = ['hostel', 'room_type', 'status', 'floor']
    search_fields = ['room_number', 'hostel__name']
    fieldsets = (
        ('Room Details', {
            'fields': ('hostel', 'room_number', 'room_type', 'floor')
        }),
        ('Capacity and Status', {
            'fields': ('capacity', 'current_occupants', 'status')
        }),
        ('Financial', {
            'fields': ('rent_per_month',)
        }),
        ('Amenities', {
            'fields': ('amenities',)
        }),
    )
