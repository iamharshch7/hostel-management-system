"""Models for payments app."""
from django.db import models
from bookings.models import Booking


class Payment(models.Model):
    """Payment model."""
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('check', 'Check'),
        ('bank_transfer', 'Bank Transfer'),
        ('online', 'Online Payment'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
    ]
    
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    transaction_id = models.CharField(max_length=100, unique=True, blank=True)
    payment_month = models.CharField(max_length=50, help_text="e.g., Jan 2024")
    receipt_number = models.CharField(max_length=100, unique=True)
    payment_for = models.CharField(max_length=100, help_text="e.g., Rent, Advance, Maintenance")
    remarks = models.TextField(blank=True)
    verified_by = models.CharField(max_length=200, blank=True)
    verification_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payment {self.receipt_number} - {self.booking.student.roll_number}"

    class Meta:
        ordering = ['-payment_date']
        verbose_name_plural = "Payments"


class PaymentSchedule(models.Model):
    """Payment schedule model."""
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='schedule')
    start_date = models.DateField()
    end_date = models.DateField()
    frequency = models.CharField(max_length=20, choices=[
        ('monthly', 'Monthly'),
        ('quarterly', 'Quarterly'),
        ('annual', 'Annual'),
    ])
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    due_date = models.DateField()
    next_due_date = models.DateField(null=True, blank=True)
    total_payments = models.PositiveIntegerField()
    completed_payments = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Schedule {self.booking.student.roll_number}"

    class Meta:
        verbose_name_plural = "Payment Schedules"
