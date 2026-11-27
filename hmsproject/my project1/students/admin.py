"""Admin configuration for students app."""
from django.contrib import admin
from .models import Student, StudentVerification


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    """Admin for Student model."""
    list_display = ['roll_number', 'user', 'phone', 'course', 'semester', 'is_active']
    list_filter = ['is_active', 'semester', 'course', 'university']
    search_fields = ['roll_number', 'user__first_name', 'user__last_name', 'phone']
    fieldsets = (
        ('User Account', {
            'fields': ('user', 'roll_number')
        }),
        ('Personal Information', {
            'fields': ('phone', 'date_of_birth', 'gender')
        }),
        ('Address Details', {
            'fields': ('address', 'city', 'state', 'postal_code')
        }),
        ('Emergency Contact', {
            'fields': ('emergency_contact_name', 'emergency_contact_phone')
        }),
        ('Parent Information', {
            'fields': ('parent_name', 'parent_phone', 'parent_email')
        }),
        ('Academic Information', {
            'fields': ('course', 'semester', 'university', 'admission_date')
        }),
        ('Documents', {
            'fields': ('document_path',)
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
    )


@admin.register(StudentVerification)
class StudentVerificationAdmin(admin.ModelAdmin):
    """Admin for StudentVerification model."""
    list_display = ['student', 'status', 'verified_by', 'verification_date']
    list_filter = ['status', 'verification_date']
    search_fields = ['student__roll_number', 'student__user__first_name']
    readonly_fields = ['created_at', 'updated_at']
