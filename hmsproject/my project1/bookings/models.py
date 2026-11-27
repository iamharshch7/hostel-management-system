"""Models for bookings app."""
from django.db import models
from students.models import Student
from hostel.models import Room


class Booking(models.Model):
    """Booking model."""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='bookings')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    check_in_date = models.DateField()
    check_out_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    booking_date = models.DateTimeField(auto_now_add=True)
    approval_date = models.DateTimeField(null=True, blank=True)
    approved_by = models.CharField(max_length=200, blank=True)
    remarks = models.TextField(blank=True)
    duration_months = models.PositiveIntegerField(default=12)
    total_rent = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    advance_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student.roll_number} - {self.room.room_number}"

    class Meta:
        ordering = ['-created_at']
        unique_together = ['student', 'room', 'check_in_date']


class BookingHistory(models.Model):
    """Booking history model."""
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='history')
    action = models.CharField(max_length=100)
    changed_by = models.CharField(max_length=200)
    change_date = models.DateTimeField(auto_now_add=True)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.booking} - {self.action}"

    class Meta:
        verbose_name_plural = "Booking Histories"
        ordering = ['-change_date']
