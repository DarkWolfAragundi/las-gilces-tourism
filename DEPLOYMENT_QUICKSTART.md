# 🚀 Guía Rápida de Despliegue

## Archivos Importantes

- **`DEPLOY_PYTHONANYWHERE.md`** - Guía completa paso a paso para desplegar en PythonAnywhere
- **`pythonanywhere_wsgi.py`** - Archivo WSGI de referencia (necesitarás editarlo con tu usuario)
- **`.env.pythonanywhere`** - Plantilla de variables de entorno

## Resumen de Pasos

1. **Crear cuenta** en [PythonAnywhere](https://www.pythonanywhere.com/registration/register/beginner/)
2. **Subir proyecto** (Git o manual)
3. **Crear virtualenv** y instalar dependencias
4. **Configurar Web App** en dashboard
5. **Editar WSGI file** con tus rutas
6. **Ejecutar migraciones** y collectstatic
7. **¡Lanzar!** 🎉

## Comandos Esenciales

```bash
# En consola Bash de PythonAnywhere:
mkvirtualenv las-gilces-env --python=/usr/bin/python3.10
cd ~/las-gilces-tourism
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

## Soporte

Lee la guía completa en `DEPLOY_PYTHONANYWHERE.md` para instrucciones detalladas.
