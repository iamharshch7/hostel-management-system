"""Django app configuration for bookings."""
from django.apps import AppConfig


class BookingsConfig(AppConfig):
    """Bookings app config."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'bookings'
