@echo off
echo ================================
echo Las Gilces Tourism - Setup
echo ================================
echo.

REM Check if virtual environment exists
if exist venv\ (
    echo Virtual environment already exists.
) else (
    echo Creating virtual environment...
    python -m venv venv
)

echo.
echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Creating media directories...
if not exist media mkdir media
if not exist media\services mkdir media\services
if not exist media\packages mkdir media\packages
if not exist media\qr_codes mkdir media\qr_codes
if not exist media\gallery mkdir media\gallery
if not exist media\blog mkdir media\blog
if not exist media\pages mkdir media\pages

echo.
echo Creating static directory...
if not exist static mkdir static

echo.
echo Copying .env.example to .env if it doesn't exist...
if not exist .env (
    copy .env.example .env
    echo .env file created. Please edit it with your configuration.
) else (
    echo .env file already exists.
)

echo.
echo Running migrations...
python manage.py migrate

echo.
echo ================================
echo Setup complete!
echo ================================
echo.
echo Next steps:
echo 1. Edit .env file with your configuration
echo 2. Create superuser: python manage.py createsuperuser
echo 3. Run server: python manage.py runserver
echo.
pause
