@echo off
REM Hostel Management System - Quick Start Script

echo.
echo ========================================
echo Hostel Management System
echo ========================================
echo.

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

echo.
echo Starting Django development server...
echo The application will be available at: http://127.0.0.1:8000/admin/
echo.
echo Login Credentials:
echo Username: admin
echo Password: admin123
echo.
echo Press Ctrl+C to stop the server.
echo.

REM Run the development server
python manage.py runserver

pause
