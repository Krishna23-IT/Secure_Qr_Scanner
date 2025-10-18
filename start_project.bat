@echo off
echo ============================
echo Starting Secure QR Scanner Project...
echo ============================

REM Navigate to your Django project directory
cd /d "C:\Users\Dell\OneDrive\Desktop\Vishva Project 2\secure_qr_scanner"

REM Activate virtual environment
call venv\Scripts\activate

REM Open project in default browser
start http://127.0.0.1:8000

REM Run the Django development server
python manage.py runserver

pause
