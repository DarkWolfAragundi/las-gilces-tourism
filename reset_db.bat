@echo off
echo Deteniendo procesos de Python...
taskkill /F /IM python.exe /T
timeout /t 2 /nobreak >nul

echo.
echo Eliminando base de datos y migraciones antiguas...
if exist db.sqlite3 del db.sqlite3
if exist tourism\migrations\0001_initial.py del tourism\migrations\0001_initial.py
if exist tourism\migrations\__pycache__ rmdir /s /q tourism\migrations\__pycache__

echo.
echo Creando nuevas migraciones...
venv\Scripts\python manage.py makemigrations tourism

echo.
echo Aplicando migraciones...
venv\Scripts\python manage.py migrate

echo.
echo Iniciando servidor...
venv\Scripts\python manage.py runserver
