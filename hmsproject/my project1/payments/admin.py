"""Admin configuration for payments app."""
from django.contrib import admin
from .models import Payment, PaymentSchedule


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Admin for Payment model."""
    list_display = ['receipt_number', 'booking', 'amount', 'payment_date', 'status', 'payment_method']
    list_filter = ['status', 'payment_method', 'payment_date']
    search_fields = ['receipt_number', 'booking__student__roll_number', 'transaction_id']
    fieldsets = (
        ('Booking Information', {
            'fields': ('booking',)
        }),
        ('Payment Details', {
            'fields': ('receipt_number', 'amount', 'payment_date', 'payment_month', 'payment_for')
        }),
        ('Payment Method', {
            'fields': ('payment_method', 'transaction_id')
        }),
        ('Status', {
            'fields': ('status', 'verified_by', 'verification_date')
        }),
        ('Remarks', {
            'fields': ('remarks',)
        }),
    )
    readonly_fields = ['created_at', 'updated_at']


@admin.register(PaymentSchedule)
class PaymentScheduleAdmin(admin.ModelAdmin):
    """Admin for PaymentSchedule model."""
    list_display = ['booking', 'frequency', 'amount', 'due_date', 'completed_payments', 'total_payments']
    list_filter = ['frequency', 'due_date']
    search_fields = ['booking__student__roll_number']
    readonly_fields = ['created_at', 'updated_at']
