#!/usr/bin/env python
"""Create sample data for Hostel Management System."""
import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hmsproject.settings')
django.setup()

from django.contrib.auth import get_user_model
from hostel.models import Hostel, RoomType, Room
from students.models import Student

User = get_user_model()

print('Creating sample data...')

# Create admin if missing
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@hostelms.com', 'admin123')
    print('Created admin user')
else:
    print('Admin exists')

# Create a sample user and student
if not User.objects.filter(username='jdoe').exists():
    u = User.objects.create_user(username='jdoe', first_name='John', last_name='Doe', email='jdoe@example.com', password='password')
    student = Student.objects.create(
        user=u,
        roll_number='R001',
        phone='9999999999',
        date_of_birth=date(2003,1,1),
        gender='male',
        address='123 Main Street',
        city='Metropolis',
        state='State',
        postal_code='123456',
        emergency_contact_name='Parent',
        emergency_contact_phone='8888888888',
        parent_name='Parent',
        parent_phone='8888888888',
        parent_email='parent@example.com',
        course='BSc Computer Science',
        semester=3,
        university='Example University',
        admission_date=date.today(),
    )
    print('Created sample student: R001')
else:
    student = Student.objects.get(user__username='jdoe')
    print('Sample student exists')

# Create room types
rt_single, _ = RoomType.objects.get_or_create(name='single', defaults={'capacity':1})
rt_double, _ = RoomType.objects.get_or_create(name='double', defaults={'capacity':2})

# Create hostel
hostel, created = Hostel.objects.get_or_create(name='Demo Hostel', defaults={
    'address':'100 Campus Road',
    'city':'Metropolis',
    'state':'State',
    'postal_code':'123456',
    'phone':'7777777777',
    'email':'hostel@example.com',
    'warden_name':'Mrs Warden',
    'total_rooms':10,
    'established_year':2018,
})
if created:
    print('Created Demo Hostel')
else:
    print('Demo Hostel exists')

# Create some rooms
for i in range(1,6):
    num = f'A10{i}'
    Room.objects.get_or_create(hostel=hostel, room_number=num, defaults={
        'room_type': rt_single,
        'floor':1,
        'status':'available',
        'rent_per_month':2500.00,
        'capacity':1,
        'current_occupants':0,
        'amenities':'Fan,Light,Bed'
    })
for i in range(6,11):
    num = f'A10{i}'
    Room.objects.get_or_create(hostel=hostel, room_number=num, defaults={
        'room_type': rt_double,
        'floor':1,
        'status':'available',
        'rent_per_month':4000.00,
        'capacity':2,
        'current_occupants':0,
        'amenities':'Fan,Light,Bed'
    })

print('Rooms created or exist')

print('Sample data creation complete.')
