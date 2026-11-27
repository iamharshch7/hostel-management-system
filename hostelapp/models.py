from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# ======================
# HOSTEL
# ======================
class Hostel(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# ======================
# ROOM
# ======================
class Room(models.Model):
    hostel = models.ForeignKey(Hostel, on_delete=models.CASCADE)
    room_number = models.CharField(max_length=20)

    class Meta:
        unique_together = ("hostel", "room_number")

    def __str__(self):
        return f"{self.hostel.name} - Room {self.room_number}"


# ======================
# BED
# ======================
class Bed(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    bed_number = models.IntegerField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"Bed {self.bed_number} - Room {self.room.room_number}"


# ======================
# STUDENT (SINGLE SOURCE OF TRUTH)
# ======================
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    # Admin + Student profile
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=15)

    # Academic info (student dashboard)
    course = models.CharField(max_length=100, blank=True)
    year = models.CharField(max_length=10, blank=True)
    parent_contact = models.CharField(max_length=15, blank=True)

    # Hostel allocation
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, blank=True)
    bed = models.ForeignKey(Bed, on_delete=models.SET_NULL, null=True, blank=True)
    allotted_date = models.DateField(null=True, blank=True)

    # Admin-only
    generated_password = models.CharField(max_length=50)

    def __str__(self):
        return self.name


# ======================
# FEE
# ======================
class Fee(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="fees")
    month = models.CharField(max_length=20)
    total_fee = models.DecimalField(max_digits=10, decimal_places=2)
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    status = models.CharField(
        max_length=10,
        choices=[("Pending", "Pending"), ("Paid", "Paid")],
        default="Pending"
    )

    paid_on = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ("student", "month")   # ✅ KEY FIX

    @property
    def pending_fee(self):
        return self.total_fee - self.amount

    def save(self, *args, **kwargs):
        if self.pending_fee <= 0:
            self.status = "Paid"
            self.paid_on = timezone.now().date()
        else:
            self.status = "Pending"
            self.paid_on = None
        super().save(*args, **kwargs)



# ======================
# NOTICE
# ======================
class Notice(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# ======================
# COMPLAINT
# ======================
class Complaint(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    category = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    description = models.TextField()
    status = models.CharField(max_length=20, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)




    def __str__(self):
        return f"{self.student.name} - {self.category}"
