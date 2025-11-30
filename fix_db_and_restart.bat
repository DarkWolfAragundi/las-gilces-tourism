@echo off
echo Deteniendo procesos de Python para liberar la base de datos...
taskkill /F /IM python.exe /T
timeout /t 2 /nobreak >nul

echo.
echo Aplicando migraciones...
venv\Scripts\python manage.py makemigrations tourism
venv\Scripts\python manage.py migrate

echo.
echo Iniciando servidor...
venv\Scripts\python manage.py runserver
