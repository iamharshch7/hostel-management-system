"""Models for hostel app."""
from django.db import models


class Hostel(models.Model):
    """Hostel model."""
    name = models.CharField(max_length=200, unique=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    warden_name = models.CharField(max_length=200)
    total_rooms = models.PositiveIntegerField()
    established_year = models.IntegerField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Hostels"
        ordering = ['-created_at']


class RoomType(models.Model):
    """Room type model."""
    ROOM_TYPE_CHOICES = [
        ('single', 'Single'),
        ('double', 'Double'),
        ('triple', 'Triple'),
        ('quad', 'Quad'),
    ]
    
    name = models.CharField(max_length=50, choices=ROOM_TYPE_CHOICES, unique=True)
    capacity = models.PositiveIntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.get_name_display()

    class Meta:
        ordering = ['name']


class Room(models.Model):
    """Room model."""
    STATUS_CHOICES = [
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('maintenance', 'Maintenance'),
    ]
    
    hostel = models.ForeignKey(Hostel, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.CharField(max_length=50)
    room_type = models.ForeignKey(RoomType, on_delete=models.PROTECT)
    floor = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    rent_per_month = models.DecimalField(max_digits=10, decimal_places=2)
    capacity = models.PositiveIntegerField()
    current_occupants = models.PositiveIntegerField(default=0)
    amenities = models.TextField(help_text="Comma separated amenities")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.hostel.name} - Room {self.room_number}"

    class Meta:
        unique_together = ['hostel', 'room_number']
        ordering = ['hostel', 'floor', 'room_number']
        verbose_name_plural = "Rooms"
