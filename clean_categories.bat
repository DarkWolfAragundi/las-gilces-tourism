@echo off
echo === Limpiando Categorias ===
echo.

call venv\Scripts\activate.bat

python manage.py clean_categories

pause
