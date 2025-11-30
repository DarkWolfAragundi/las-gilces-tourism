@echo off
echo === Actualizando Categorias de Servicios ===
echo.

call venv\Scripts\activate.bat

python manage.py update_categories

pause
