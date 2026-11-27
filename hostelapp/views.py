from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from functools import wraps
from django.utils import timezone
from django.contrib.auth.models import User
from django.utils.crypto import get_random_string
from flask import request
from openpyxl import Workbook
from django.http import HttpResponse
from .models import Fee
from decimal import Decimal


from .models import (
    Hostel, Room, Bed, Student,
    Fee, Notice, Complaint
)

# ======================================================
# ADMIN ONLY DECORATOR
# ======================================================
def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            return redirect("student_dashboard")
        return view_func(request, *args, **kwargs)
    return wrapper


# ======================================================
# PUBLIC
# ======================================================
def home(request):
    return render(request, "hostelapp/home.html")


def login_choice(request):
    return render(request, "hostelapp/login_choice.html")


# ======================================================
# AUTH
# ======================================================
def admin_login(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST["username"],
            password=request.POST["password"]
        )
        if user and user.is_staff:
            login(request, user)
            return redirect("admin_dashboard")
        messages.error(request, "Invalid admin credentials")
    return render(request, "hostelapp/admin_login.html")


def student_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST["email"],
            password=request.POST["password"]
        )
        if user and not user.is_staff:
            login(request, user)
            return redirect("student_dashboard")
        messages.error(request, "Invalid credentials")
    return render(request, "hostelapp/student_login.html")


def user_logout(request):
    logout(request)
    return redirect("login_choice")


# ======================================================
# DASHBOARDS
# ======================================================
@login_required(login_url="/admin-login/")
@admin_required
def admin_dashboard(request):
    return render(request, "hostelapp/admin_dashboard.html", {
        "total_hostels": Hostel.objects.count(),
        "total_rooms": Room.objects.count(),
        "total_beds": Bed.objects.count(),
        "available_beds": Bed.objects.filter(is_available=True).count(),
        "total_occupied_beds": Bed.objects.filter(is_available=False).count(),
    })


@login_required(login_url="/student/login/")
def student_dashboard(request):
    student = get_object_or_404(Student, user=request.user)

    fees = Fee.objects.filter(student=student)
    notices = Notice.objects.filter(is_active=True)
    complaints = Complaint.objects.filter(student=student)

    return render(request, "hostelapp/student_dashboard.html", {
        "student": student,
        "fees": fees,
        "notices": notices,
        "complaints": complaints
    })



# ======================================================
# STUDENT MANAGEMENT (ADMIN)
# ======================================================
@login_required(login_url="/admin-login/")
@admin_required
def student_list(request):
    students = Student.objects.select_related("room", "bed")
    return render(request, "hostelapp/student_list.html", {"students": students})


@login_required(login_url="/admin-login/")
@admin_required
def add_student(request):
    student_id = request.GET.get("edit")
    student = None

    if student_id:
        student = get_object_or_404(Student, id=student_id)

    available_beds = Bed.objects.filter(is_available=True)
    if student and student.bed:
        available_beds = available_beds | Bed.objects.filter(id=student.bed.id)

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        roll_no = request.POST.get("roll_no", "").strip()
        email = request.POST.get("email", "").strip()
        bed_id = request.POST.get("bed")

        # ================= EDIT =================
        if student:
            student.name = name
            student.roll_no = roll_no
            student.email = email

            # update auth user
            student.user.email = email
            student.user.username = email
            student.user.save()

            # handle bed change
            if student.bed and (not bed_id or int(bed_id) != student.bed.id):
                student.bed.is_available = True
                student.bed.save()
                student.bed = None
                student.room = None

            if bed_id:
                bed = Bed.objects.get(id=bed_id)
                bed.is_available = False
                bed.save()
                student.bed = bed
                student.room = bed.room

            student.save()
            messages.success(request, "Student updated successfully")
            return redirect("student_list")

        # ================= ADD =================
        password = f"{roll_no}@{get_random_string(4)}"

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        bed = None
        room = None
        if bed_id:
            bed = Bed.objects.get(id=bed_id)
            bed.is_available = False
            bed.save()
            room = bed.room

        Student.objects.create(
            user=user,
            name=name,
            roll_no=roll_no,
            email=email,
            room=room,
            bed=bed,
            generated_password=password
        )

        messages.success(
            request,
            f"Student added | Username: {email} | Password: {password}"
        )
        return redirect("student_list")

    return render(request, "hostelapp/add_student.html", {
        "student": student,
        "available_beds": available_beds
    })



@login_required(login_url="/admin-login/")
@admin_required
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if student.bed:
        student.bed.is_available = True
        student.bed.save()

    student.user.delete()
    student.delete()
    return redirect("student_list")


# ======================================================
# ROOM & BED
# ======================================================
@login_required(login_url="/admin-login/")
@admin_required
def room_management(request):
    hostels = Hostel.objects.all()
    rooms = Room.objects.all()

    if request.method == "POST":
        hostel_id = request.POST.get("hostel")
        room_number = request.POST.get("room_number")
        bed_count = request.POST.get("bed_count")

        if not hostel_id or not room_number or not bed_count:
            messages.error(request, "Please fill all fields")
            return redirect("room_management")

        hostel = get_object_or_404(Hostel, id=hostel_id)

        # Prevent duplicate room number in same hostel
        if Room.objects.filter(hostel=hostel, room_number=room_number).exists():
            messages.error(request, "Room number already exists in this hostel")
            return redirect("room_management")

        # Create room
        room = Room.objects.create(hostel=hostel, room_number=room_number)

        # Create beds
        for i in range(1, int(bed_count)+1):
            Bed.objects.create(room=room, bed_number=i, is_available=True)

        messages.success(request, f"Room {room_number} added successfully")
        return redirect("room_management")

    return render(request, "hostelapp/room_management.html", {
        "hostels": hostels,
        "rooms": rooms
    })


def deallocate_bed(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if student.bed:
        bed = student.bed
        bed.is_available = True
        bed.save()

        student.bed = None
        student.room = None
        student.save()

    return redirect("student_list")

def room_detail(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    beds = Bed.objects.filter(room=room)

    return render(request, "hostelapp/room_detail.html", {
        "room": room,
        "beds": beds
    })

def edit_room(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    hostels = Hostel.objects.all()

    current_bed_count = Bed.objects.filter(room=room).count()

    if request.method == "POST":
        hostel_id = request.POST.get("hostel")
        room_number = request.POST.get("room_number")
        bed_count = int(request.POST.get("bed_count"))

        hostel = Hostel.objects.get(id=hostel_id)

        # 🔒 prevent duplicate room numbers
        if Room.objects.filter(
            hostel=hostel,
            room_number=room_number
        ).exclude(id=room.id).exists():
            messages.error(request, "Room number already exists in this hostel")
            return redirect("edit_room", room_id=room.id)

        room.hostel = hostel
        room.room_number = room_number
        room.save()

        # 🛏 Update beds
        if bed_count > current_bed_count:
            for i in range(current_bed_count + 1, bed_count + 1):
                Bed.objects.create(room=room, bed_number=i, is_available=True)

        elif bed_count < current_bed_count:
            Bed.objects.filter(
                room=room,
                bed_number__gt=bed_count,
                is_available=True
            ).delete()

        messages.success(request, "Room updated successfully")
        return redirect("room_management")

    return render(request, "hostelapp/edit_room.html", {
        "room": room,
        "hostels": hostels,
        "bed_count": current_bed_count
    })

def delete_room(request, room_id):
    room = get_object_or_404(Room, id=room_id)

    if request.method == "POST":
        # 🔓 Free all beds before deleting room
        beds = Bed.objects.filter(room=room)
        for bed in beds:
            bed.is_available = True
            bed.save()

        room.delete()
        messages.success(request, "Room deleted successfully")
        return redirect("room_management")

    return render(request, "hostelapp/delete_room.html", {
        "room": room
    })

@login_required(login_url="/admin-login/")
@admin_required
def add_bed(request, room_id):
    room = get_object_or_404(Room, id=room_id)

    if request.method == "POST":
        bed_number = request.POST.get("bed_number")

        if Bed.objects.filter(room=room, bed_number=bed_number).exists():
            messages.error(request, "Bed number already exists in this room")
            return redirect("add_bed", room_id=room.id)

        Bed.objects.create(
            room=room,
            bed_number=bed_number,
            is_available=True
        )
        messages.success(request, "Bed added successfully")
        return redirect("room_detail", room_id=room.id)

    return render(request, "hostelapp/add_bed.html", {
        "room": room
    })

@login_required(login_url="/admin-login/")
@admin_required
def add_room(request):
    hostels = Hostel.objects.all()

    if request.method == "POST":
        print("POST received:", request.POST)
        hostel_id = request.POST.get("hostel")
        room_number = request.POST.get("room_number")
        bed_count = int(request.POST.get("bed_count"))

        hostel = Hostel.objects.get(id=hostel_id)

        # 🔒 prevent duplicate room numbers
        if Room.objects.filter(
            hostel=hostel,
            room_number=room_number
        ).exists():
            messages.error(request, "Room number already exists in this hostel")
            return redirect("add_room")

        room = Room.objects.create(
            hostel=hostel,
            room_number=room_number
        )

        # 🛏 Create beds
        for i in range(1, bed_count + 1):
            Bed.objects.create(room=room, bed_number=i, is_available=True)

        messages.success(request, "Room added successfully")
        return redirect("room_management")

    return render(request, "hostelapp/add_room.html", {
        "hostels": hostels
    })



# ======================================================
# FEES
# ======================================================
@login_required(login_url="/admin-login/")
@admin_required
def fee_management(request):
    students = Student.objects.all()
    fees = Fee.objects.all().order_by("-id")

    if request.method == "POST":
        student_id = request.POST["student"]
        month = request.POST["month"]
        total_fee = Decimal(request.POST["total_fee"])
        paid_amount = Decimal(request.POST["amount"])

        # ✅ get existing OR create new
        fee, created = Fee.objects.get_or_create(
            student_id=student_id,
            month=month,
            defaults={
                "total_fee": total_fee,
                "amount": paid_amount,
            }
        )

        # if already exists → update
        if not created:
            fee.amount += paid_amount
            fee.total_fee = total_fee

        fee.save()
        return redirect("fee_management")

    return render(request, "hostelapp/fee_management.html", {
        "students": students,
        "fees": fees
    })

@login_required(login_url="/admin-login/")
@admin_required
def pay_remaining_fee(request, fee_id):
    fee = get_object_or_404(Fee, id=fee_id)

    # Pay FULL remaining amount in one click
    fee.amount = fee.total_fee
    fee.save()

    return redirect("fee_management")



@login_required(login_url="/admin-login/")
@admin_required
def delete_fee(request, fee_id):
    fee = get_object_or_404(Fee, id=fee_id)
    fee.delete()
    return redirect("fee_management")
import datetime
import openpyxl
from django.http import HttpResponse
@login_required(login_url="/admin-login/")
@admin_required
def export_fee_excel(request):
    wb = Workbook()
    ws = wb.active
    ws.title = "Fee Records"

    # Header row
    ws.append([
        "Student",
        "Month",
        "Total Fee",
        "Paid Amount",
        "Pending Fee",
        "Status",
        "Paid On"
    ])

    fees = Fee.objects.select_related("student").all()

    for fee in fees:
        # Handle paid_on safely
        if fee.paid_on:
            if isinstance(fee.paid_on, str):
                paid_on = fee.paid_on
            else:
                paid_on = fee.paid_on.strftime("%d-%m-%Y")
        else:
            paid_on = ""

        ws.append([
            fee.student.name,
            fee.month,
            fee.total_fee,
            fee.amount,
            fee.pending_fee,
            fee.status,
            paid_on
        ])

    # Create response
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="fee_records.xlsx"'

    # SAVE DIRECTLY TO RESPONSE ✅
    wb.save(response)

    return response

# ======================================================
# NOTICES
# ======================================================
@login_required(login_url="/admin-login/")
@admin_required
def notice_management(request):
    notices = Notice.objects.all()
    if request.method == "POST":
        Notice.objects.create(
            title=request.POST["title"],
            message=request.POST["message"]
        )
        return redirect("notice_management")
    return render(request, "hostelapp/notice_management.html", {
        "notices": notices
    })
@login_required(login_url="/admin-login/")
@admin_required
def edit_notice(request, id):
    notice = get_object_or_404(Notice, id=id)

    if request.method == "POST":
        notice.title = request.POST["title"]
        notice.message = request.POST["message"]
        notice.is_active = "is_active" in request.POST
        notice.save()
        return redirect("notice_management")

    return render(request, "hostelapp/edit_notice.html", {
        "notice": notice
    })
@login_required(login_url="/admin-login/")
@admin_required
def delete_notice(request, id):
    notice = get_object_or_404(Notice, id=id)
    notice.delete()
    return redirect("notice_management")
@login_required
def student_notices(request):
    notices = Notice.objects.filter(is_active=True)
    return render(request, "hostelapp/student_notices.html", {
        "notices": notices
    })  


# ======================================================
# COMPLAINTS
# ======================================================
@login_required
def submit_complaint(request):
    student = get_object_or_404(Student, user=request.user)

    if request.method == "POST":
        title = request.POST.get("title")
        message = request.POST.get("message")

        if not title or not message:
            messages.error(request, "All fields are required")
            return redirect("submit_complaint")

        Complaint.objects.create(
            student=student,
            title=title,
            description=message
        )

        messages.success(request, "Complaint submitted successfully ✅")
        return redirect("submit_complaint")

    complaints = Complaint.objects.filter(student=student)

    return render(request, "hostelapp/submit_complaint.html", {
        "complaints": complaints
    })



@login_required
def my_complaints(request):
    student = Student.objects.get(user=request.user)
    complaints = Complaint.objects.filter(student=student)

    return render(request, "hostelapp/my_complaints.html", {
        "complaints": complaints
    })


@login_required(login_url="/admin-login/")
@admin_required
def update_complaint(request, id):
    complaint = Complaint.objects.get(id=id)

    if request.method == "POST":
        complaint.status = request.POST.get('status')
        complaint.admin_remark = request.POST.get('admin_remark')
        complaint.save()

        return redirect('admin_complaints')  # <-- match urls.py EXACTLY

    return render(request, 'hostelapp/update_complaint.html', {
        'complaint': complaint
    })


@login_required(login_url="/admin-login/")
@admin_required
def delete_complaint(request, id):
    complaint = get_object_or_404(Complaint, id=id)
    complaint.delete()
    return redirect("admin_complaints")


from django.contrib.auth import logout
from django.shortcuts import redirect

def student_logout(request):
    logout(request)
    return redirect("student_login")


#===================student profile======================   
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Student, Room, Fee, Notice, Complaint

def student_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )
        except User.DoesNotExist:
            user = None

        if user and not user.is_staff:
            login(request, user)
            return redirect("student_dashboard")
        else:
            messages.error(request, "Invalid email or password")

    return render(request, "hostelapp/student_login.html")


#====================student dashboard======================

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Student, Complaint

@login_required(login_url="/student/login/")
def student_dashboard(request):
    student = get_object_or_404(Student, user=request.user)

    # ================= POST: ADD COMPLAINT =================
    if request.method == "POST":
        category = request.POST.get("category")
        description = request.POST.get("description")

        if category and description:
            Complaint.objects.create(
                student=student,
                category=category,
                description=description,
                status="Pending"
            )
            messages.success(request, "Complaint submitted successfully")
        else:
            messages.error(request, "All fields are required")

        return redirect("student_dashboard")

    # ================= GET DATA =================
    fees = Fee.objects.filter(student=student).order_by("-id")
    notices = Notice.objects.filter(is_active=True).order_by("-id")
    complaints = Complaint.objects.filter(student=student).order_by("-created_at")

    return render(request, "hostelapp/student_dashboard.html", {
        "student": student,
        "fees": fees,
        "notices": notices,
        "complaints": complaints
    })



from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Complaint


def admin_complaints(request):
    complaints = Complaint.objects.all().order_by('-id')
    return render(
        request,
        "hostelapp/admin_complaints.html",
        {"complaints": complaints}
    )

