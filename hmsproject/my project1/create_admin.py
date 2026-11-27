#!/usr/bin/env python
"""Script to create a superuser for the Hostel Management System."""
import os
import sys
import django
from django.contrib.auth import get_user_model

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hmsproject.settings')
django.setup()

User = get_user_model()

# Check if admin already exists
if User.objects.filter(username='admin').exists():
    print("Admin user already exists.")
    sys.exit(0)

# Create admin user
admin_user = User.objects.create_superuser(
    username='admin',
    email='admin@hostelms.com',
    password='admin123'
)

print(f"Admin user created successfully!")
print(f"Username: {admin_user.username}")
print(f"Email: {admin_user.email}")
print(f"You can now login at /admin/ with username 'admin' and password 'admin123'")
