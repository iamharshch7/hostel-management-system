# Quick Start Guide - Hostel Management System

## Overview
This is a fully functional Django Hostel Management System with complete database models, admin interface, and sample code for managing hostels, students, room bookings, and payments.

## ✅ Project Status
- ✓ Django 4.2.7 configured
- ✓ 4 Django apps created (hostel, students, bookings, payments)
- ✓ Complete database models implemented
- ✓ Admin interface configured
- ✓ URL routing set up
- ✓ Database migrations applied
- ✓ Admin user created

## 🚀 Getting Started (Windows)

### Option 1: Using Batch Script (Easiest)
1. Double-click `run_server.bat` in the project root
2. Wait for the server to start
3. Open browser: http://127.0.0.1:8000/admin/
4. Login with:
   - Username: `admin`
   - Password: `admin123`

### Option 2: Manual Command Line

#### Step 1: Open PowerShell
- Navigate to the project folder:
```powershell
cd "c:\Users\Asus\Downloads\Hostel-Management-System-main\Hostel-Management-System-main\hmsproject\my project1"
```

#### Step 2: Activate Virtual Environment
```powershell
.\.venv\Scripts\Activate.ps1
```

If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### Step 3: Run Development Server
```powershell
python manage.py runserver
```

#### Step 4: Access Admin Interface
- Open browser: http://127.0.0.1:8000/admin/
- Login with admin/admin123

---

## 📊 Admin Interface Features

### Hostel Management
- **URL:** http://127.0.0.1:8000/admin/hostel/hostel/
- Add hostels with:
  - Name, address, city, state, postal code
  - Contact details (phone, email)
  - Warden information
  - Total rooms and established year

### Room Management
- **URL:** http://127.0.0.1:8000/admin/hostel/room/
- Features:
  - Room types (Single, Double, Triple, Quad)
  - Floor and room number tracking
  - Status management (Available, Occupied, Maintenance)
  - Rent per month and capacity tracking
  - Amenities listing

### Student Management
- **URL:** http://127.0.0.1:8000/admin/students/student/
- Features:
  - Student registration with roll number
  - Personal details (phone, DOB, gender, address)
  - Emergency contact information
  - Parent contact details
  - Academic information (course, semester, university)
  - Document upload capability
  - Active/Inactive status

### Booking Management
- **URL:** http://127.0.0.1:8000/admin/bookings/booking/
- Features:
  - Create bookings for students
  - Track check-in and check-out dates
  - Booking status workflow
  - Duration and total rent calculation
  - Advance payment tracking
  - Booking history logs

### Payment Management
- **URL:** http://127.0.0.1:8000/admin/payments/payment/
- Features:
  - Record payments with various methods (Cash, Check, Bank Transfer, Online)
  - Payment status tracking
  - Receipt number generation
  - Transaction ID recording
  - Payment verification
  - Payment schedules
  - Monthly payment tracking

---

## 🔑 Admin Login Credentials
- **Username:** admin
- **Password:** admin123

⚠️ **Change these credentials in production!**

---

## 📁 Project Structure

```
my project1/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── README.md                 # Detailed documentation
├── QUICKSTART.md             # This file
├── create_admin.py           # Admin user creation script
├── run_server.bat            # Quick start batch file
├── db.sqlite3                # SQLite database
│
├── hmsproject/              # Main Django project
│   ├── settings.py          # Project configuration
│   ├── urls.py              # URL routing
│   ├── asgi.py              # ASGI configuration
│   └── wsgi.py              # WSGI configuration
│
├── hostel/                  # Hostel management app
│   ├── models.py            # Hostel, RoomType, Room models
│   ├── admin.py             # Admin interface setup
│   ├── views.py             # Views
│   └── urls.py              # App URLs
│
├── students/                # Student management app
│   ├── models.py            # Student, StudentVerification models
│   ├── admin.py             # Admin interface
│   ├── views.py             # Views
│   └── urls.py              # App URLs
│
├── bookings/                # Booking management app
│   ├── models.py            # Booking, BookingHistory models
│   ├── admin.py             # Admin interface
│   ├── views.py             # Views
│   └── urls.py              # App URLs
│
└── payments/                # Payment management app
    ├── models.py            # Payment, PaymentSchedule models
    ├── admin.py             # Admin interface
    ├── views.py             # Views
    └── urls.py              # App URLs
```

---

## 🔧 Configuration

### Change Admin Password
1. Login to admin panel at http://127.0.0.1:8000/admin/
2. Click on your username (admin) in the top right
3. Scroll down and change password
4. Click "Change password"

### Use Different Port
```powershell
python manage.py runserver 8001
```
Then access: http://127.0.0.1:8001/admin/

### Change Database
Edit `hmsproject/settings.py` to use PostgreSQL or MySQL instead of SQLite.

### Change Secret Key (Production)
1. Open `hmsproject/settings.py`
2. Generate new key: https://djecrety.ir/
3. Replace `SECRET_KEY` value
4. Set `DEBUG = False` before deploying

---

## 📱 Sample Data Setup

### 1. Create a Hostel
1. Go to Admin > Hostels > Add Hostel
2. Fill in details:
   - Name: "ABC Boys Hostel"
   - City: "Mumbai"
   - Warden: "Mr. John Doe"
   - Total Rooms: 50
   - Established Year: 2020
3. Save

### 2. Add Room Types
Admin > Room Types > Add Room Type
- Single Capacity: 1
- Double Capacity: 2
- Triple Capacity: 3

### 3. Add Rooms
Admin > Rooms > Add Room
- Select hostel
- Room Number: "A101"
- Room Type: Single
- Floor: 1
- Rent: 5000
- Capacity: 1
- Status: Available

### 4. Register a Student
1. First create a User in Django Admin > Users > Add User
2. Then create Student record:
   - Admin > Students > Add Student
   - Fill all details
   - Save

### 5. Create a Booking
Admin > Bookings > Add Booking
- Select student and room
- Check-in date: Today
- Duration: 12 months
- Status: Pending

### 6. Record Payment
Admin > Payments > Add Payment
- Select booking
- Amount: 5000
- Payment Date: Today
- Method: Cash
- Receipt Number: RCP001
- Status: Completed

---

## 🛠️ Useful Commands

### Run Migrations
```powershell
python manage.py migrate
```

### Create New Django App
```powershell
python manage.py startapp myapp
```

### Make Migrations
```powershell
python manage.py makemigrations
```

### Database Shell
```powershell
python manage.py shell
```

### Collect Static Files
```powershell
python manage.py collectstatic
```

### Run Tests
```powershell
python manage.py test
```

---

## 🐛 Troubleshooting

### Issue: Virtual environment not activating
**Solution:** Enable script execution in PowerShell
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Port 8000 already in use
**Solution:** Use different port
```powershell
python manage.py runserver 8001
```

### Issue: Database errors
**Solution:** Delete db.sqlite3 and run migrations again
```powershell
Remove-Item db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Issue: Static files not loading
**Solution:** Create static directory and collect static files
```powershell
mkdir static
python manage.py collectstatic
```

### Issue: Admin not found
**Solution:** Recreate admin user
```powershell
python create_admin.py
```

---

## 🚀 Next Steps

### Add Features
1. Create custom templates for public views
2. Implement email notifications
3. Add payment gateway integration
4. Create dashboards and reports
5. Add REST API using Django REST Framework

### Example: Add Django REST Framework
```powershell
pip install djangorestframework
```

Then add to `hmsproject/settings.py`:
```python
INSTALLED_APPS = [
    ...
    'rest_framework',
]
```

### Security Steps Before Production
1. Set `DEBUG = False` in settings.py
2. Generate secure SECRET_KEY
3. Set `ALLOWED_HOSTS` to your domain
4. Use PostgreSQL or MySQL instead of SQLite
5. Use environment variables for sensitive data
6. Set up HTTPS with SSL certificate
7. Configure CORS if needed

---

## 📚 Learning Resources

- Django Official Docs: https://docs.djangoproject.com/
- Django Admin Documentation: https://docs.djangoproject.com/en/4.2/ref/contrib/admin/
- Django Models: https://docs.djangoproject.com/en/4.2/topics/db/models/
- Django Views: https://docs.djangoproject.com/en/4.2/topics/http/views/

---

## 💾 Backup Database

To backup your data:
```powershell
Copy-Item db.sqlite3 db.sqlite3.backup
```

To restore:
```powershell
Copy-Item db.sqlite3.backup db.sqlite3
```

---

## 📧 Support

For issues or feature requests, refer to the README.md file for comprehensive documentation.

---

## ✨ Features Summary

✅ Multi-app Django architecture
✅ Complete database models
✅ Admin interface with filters and search
✅ Student verification workflow
✅ Booking management system
✅ Payment tracking and reports
✅ Document upload support
✅ Historical tracking (booking and payment history)
✅ Customizable room types and amenities
✅ Comprehensive admin interface

---

**Last Updated:** December 2025
**Django Version:** 4.2.7
**Python Version:** 3.8+
