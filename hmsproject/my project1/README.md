# Hostel Management System

A comprehensive Django-based Hostel Management System for managing hostels, students, room bookings, and payments.

## Features

### Hostel Management
- Register and manage multiple hostels
- Track hostels by location, warden details, and capacity
- Maintain room inventory with different room types

### Room Management
- Create and manage rooms with different capacities (Single, Double, Triple, Quad)
- Track room status (Available, Occupied, Maintenance)
- Set different rent amounts per room
- Manage room amenities

### Student Management
- Register students with detailed information
- Track emergency contacts and parent information
- Manage student verification status
- Upload and store student documents

### Booking Management
- Create and manage room bookings
- Track booking status (Pending, Approved, Confirmed, Cancelled, Completed)
- Manage check-in and check-out dates
- Calculate booking durations and total rent

### Payment Management
- Record payments with multiple payment methods
- Create payment schedules
- Track payment status (Pending, Completed, Failed, Refunded)
- Generate payment reports
- Maintain payment history

## Installation

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### Setup Steps

1. **Clone or Download the Project**
   ```bash
   cd "c:\Users\Asus\Downloads\Hostel-Management-System-main\Hostel-Management-System-main\hmsproject\my project1"
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create Superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

7. **Access Admin Interface**
   - Open your browser and go to: `http://127.0.0.1:8000/admin/`
   - Login with your superuser credentials

## Project Structure

```
hmsproject/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── db.sqlite3               # SQLite database
├── hmsproject/              # Main project settings
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── asgi.py              # ASGI configuration
│   ├── wsgi.py              # WSGI configuration
│   └── __init__.py
├── hostel/                  # Hostel app
│   ├── models.py            # Hostel, Room, RoomType models
│   ├── views.py             # Hostel views
│   ├── admin.py             # Admin configuration
│   ├── urls.py              # App URLs
│   └── ...
├── students/                # Students app
│   ├── models.py            # Student, StudentVerification models
│   ├── views.py             # Student views
│   ├── admin.py             # Admin configuration
│   ├── urls.py              # App URLs
│   └── ...
├── bookings/                # Bookings app
│   ├── models.py            # Booking, BookingHistory models
│   ├── views.py             # Booking views
│   ├── admin.py             # Admin configuration
│   ├── urls.py              # App URLs
│   └── ...
└── payments/                # Payments app
    ├── models.py            # Payment, PaymentSchedule models
    ├── views.py             # Payment views
    ├── admin.py             # Admin configuration
    ├── urls.py              # App URLs
    └── ...
```

## Database Models

### Hostel App
- **Hostel**: Main hostel information
- **RoomType**: Types of rooms available
- **Room**: Individual rooms with status and pricing

### Students App
- **Student**: Student information and records
- **StudentVerification**: Student verification status

### Bookings App
- **Booking**: Room booking details
- **BookingHistory**: Track booking changes

### Payments App
- **Payment**: Individual payment records
- **PaymentSchedule**: Planned payment schedules

## Usage Examples

### Create a Hostel
1. Go to Admin > Hostels > Add Hostel
2. Fill in hostel details (name, address, warden info, etc.)
3. Save

### Add a Room
1. Go to Admin > Rooms > Add Room
2. Select hostel and room type
3. Set room number, floor, rent, and capacity
4. Save

### Register a Student
1. Create a user first in Django Admin
2. Go to Students > Add Student
3. Fill in student details
4. Save

### Create a Booking
1. Go to Admin > Bookings > Add Booking
2. Select student and room
3. Set check-in date and duration
4. Set booking status
5. Save

### Record a Payment
1. Go to Admin > Payments > Add Payment
2. Select booking
3. Enter payment amount, method, and date
4. Set receipt number
5. Save

## API URLs

### Hostel App
- `/hostel/list/` - List all hostels
- `/hostel/<id>/` - Hostel details
- `/hostel/rooms/` - List all rooms
- `/hostel/rooms/availability/` - Check room availability

### Students App
- `/students/list/` - List all students
- `/students/<id>/` - Student details
- `/students/verification/` - Pending verifications

### Bookings App
- `/bookings/list/` - List all bookings
- `/bookings/<id>/` - Booking details
- `/bookings/pending/` - Pending bookings

### Payments App
- `/payments/list/` - List all payments
- `/payments/<id>/` - Payment details
- `/payments/pending/` - Pending payments
- `/payments/report/` - Payment report

## Configuration

### Settings
Edit `hmsproject/settings.py` to customize:
- Database configuration
- Installed apps
- Middleware
- Template settings
- Static and media files

### Change Secret Key (Production)
Replace `SECRET_KEY` in settings.py with a secure key before deployment.

## Development

### Create New App
```bash
python manage.py startapp myapp
```

### Make Database Changes
```bash
python manage.py makemigrations
python manage.py migrate
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Collect Static Files
```bash
python manage.py collectstatic
```

## Troubleshooting

### Database Issues
- Delete `db.sqlite3` and run migrations again
- Check for migration conflicts with `python manage.py showmigrations`

### Missing Dependencies
- Reinstall requirements: `pip install -r requirements.txt`

### Port Already in Use
- Use different port: `python manage.py runserver 8001`

## Future Enhancements

- Email notifications for bookings and payments
- SMS alerts for due payments
- Advanced payment gateway integration
- Mobile app interface
- Report generation (PDF)
- Dashboard with analytics
- Role-based access control
- Automated payment reminders

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please create an issue in the repository.

## Author

Hostel Management System Development Team
