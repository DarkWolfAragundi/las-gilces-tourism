# 🚀 Guía de Despliegue en PythonAnywhere

Esta guía te ayudará a desplegar el sitio web de **Las Gilces Tourism** en PythonAnywhere de forma gratuita.

---

## 📋 Requisitos Previos

- [ ] Cuenta gratuita en PythonAnywhere ([registrarse aquí](https://www.pythonanywhere.com/registration/register/beginner/))
- [ ] Cuenta de GitHub (opcional pero recomendado)
- [ ] Archivos del proyecto listos

---

## 🎯 Paso 1: Crear Cuenta en PythonAnywhere

1. Ve a [pythonanywhere.com](https://www.pythonanywhere.com)
2. Haz clic en **"Pricing & signup"**
3. Selecciona **"Create a Beginner account"** (gratis, sin tarjeta de crédito)
4. Completa el registro con tu email
5. Verifica tu email y accede a tu dashboard

---

## 📦 Paso 2: Subir el Proyecto

### Opción A: Usando Git (Recomendado)

1. **En tu computadora**, sube el proyecto a GitHub:
   ```bash
   cd C:\Users\gabri\.gemini\antigravity\scratch\las-gilces-tourism
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/TU_USUARIO/las-gilces-tourism.git
   git push -u origin main
   ```

2. **En PythonAnywhere**, abre una consola Bash:
   - Dashboard → **"Consoles"** → **"Bash"**
   
3. Clona tu repositorio:
   ```bash
   git clone https://github.com/TU_USUARIO/las-gilces-tourism.git
   cd las-gilces-tourism
   ```

### Opción B: Subida Manual

1. En PythonAnywhere, ve a **"Files"**
2. Crea el directorio `las-gilces-tourism`
3. Sube los archivos uno por uno (o comprime en ZIP y sube)

---

## 🐍 Paso 3: Crear Entorno Virtual

En la consola Bash de PythonAnywhere:

```bash
# Crear virtualenv
mkvirtualenv las-gilces-env --python=/usr/bin/python3.10

# Activar el entorno (debería activarse automáticamente)
workon las-gilces-env

# Navegar al proyecto
cd ~/las-gilces-tourism

# Instalar dependencias
pip install -r requirements.txt
```

> **Nota**: Si hay errores con `psycopg2-binary`, puedes comentarlo en `requirements.txt` ya que usaremos SQLite.

---

## ⚙️ Paso 4: Configurar Variables de Entorno

1. En PythonAnywhere, ve a **"Files"**
2. Edita el archivo `las-gilces-tourism/las_gilces/settings.py`
3. Busca la línea `ALLOWED_HOSTS = []` y cámbiala a:
   ```python
   ALLOWED_HOSTS = ['TU_USUARIO.pythonanywhere.com', 'localhost', '127.0.0.1']
   ```
   (Reemplaza `TU_USUARIO` con tu nombre de usuario de PythonAnywhere)

4. Busca `DEBUG = True` y considera cambiarlo a:
   ```python
   DEBUG = False  # Para producción
   ```

5. Agrega configuración de archivos estáticos (busca `STATIC_URL` y agrega debajo):
   ```python
   STATIC_URL = '/static/'
   STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
   
   MEDIA_URL = '/media/'
   MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
   ```

---

## 🗄️ Paso 5: Configurar Base de Datos

En la consola Bash:

```bash
cd ~/las-gilces-tourism

# Aplicar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser
# Sigue las instrucciones para crear tu usuario admin

# Recolectar archivos estáticos
python manage.py collectstatic --noinput
```

---

## 🌐 Paso 6: Configurar Web App

1. En PythonAnywhere Dashboard, ve a **"Web"**
2. Haz clic en **"Add a new web app"**
3. Selecciona **"Manual configuration"** (NO "Django")
4. Elige **Python 3.10**
5. Haz clic en **"Next"**

### Configurar WSGI:

1. En la página de configuración de tu web app, busca **"Code"** section
2. Haz clic en el link del archivo **WSGI configuration file**
3. **Borra todo el contenido** y pega esto (reemplaza `TU_USUARIO`):

```python
import os
import sys

# Agregar el directorio del proyecto
path = '/home/TU_USUARIO/las-gilces-tourism'
if path not in sys.path:
    sys.path.insert(0, path)

# Configurar Django settings
os.environ['DJANGO_SETTINGS_MODULE'] = 'las_gilces.settings'

# Activar virtualenv
activate_this = '/home/TU_USUARIO/.virtualenvs/las-gilces-env/bin/activate_this.py'
with open(activate_this) as f:
    exec(f.read(), {'__file__': activate_this})

# Importar WSGI application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

4. Haz clic en **"Save"**

### Configurar Virtualenv:

1. En la misma página, busca **"Virtualenv"** section
2. Ingresa la ruta: `/home/TU_USUARIO/.virtualenvs/las-gilces-env`
3. Haz clic en el ✓ (check)

### Configurar Archivos Estáticos:

1. Busca **"Static files"** section
2. Agrega dos entradas:

   | URL          | Directory                                           |
   |--------------|-----------------------------------------------------|
   | `/static/`   | `/home/TU_USUARIO/las-gilces-tourism/staticfiles`  |
   | `/media/`    | `/home/TU_USUARIO/las-gilces-tourism/media`        |

---

## 🎉 Paso 7: ¡Lanzar el Sitio!

1. En la parte superior de la página de configuración, haz clic en el botón verde **"Reload TU_USUARIO.pythonanywhere.com"**
2. Espera unos segundos
3. Haz clic en el link de tu sitio: `https://TU_USUARIO.pythonanywhere.com`

---

## ✅ Verificación

Prueba las siguientes funcionalidades:

- [ ] Homepage carga correctamente
- [ ] Imágenes y estilos se ven bien
- [ ] Admin panel funciona: `https://TU_USUARIO.pythonanywhere.com/admin`
- [ ] Package builder funciona
- [ ] Puedes crear una reserva de prueba
- [ ] Se genera el QR code

---

## 🐛 Solución de Problemas

### Error 500 - Internal Server Error

1. Ve a **"Web"** → **"Log files"**
2. Revisa el **"Error log"** para ver el error específico
3. Errores comunes:
   - `ALLOWED_HOSTS`: Asegúrate de agregar tu dominio
   - Rutas incorrectas en WSGI: Verifica que `TU_USUARIO` esté correcto
   - Migraciones: Ejecuta `python manage.py migrate` de nuevo

### Archivos estáticos no cargan

1. Verifica que ejecutaste `python manage.py collectstatic`
2. Revisa las rutas en **"Static files"** en la configuración web
3. Asegúrate que `STATIC_ROOT` esté configurado en `settings.py`

### Error de importación

1. Verifica que el virtualenv esté correctamente configurado
2. En consola Bash:
   ```bash
   workon las-gilces-env
   pip list  # Verifica que Django esté instalado
   ```

---

## 📝 Notas Importantes

- **Plan Gratuito**: Tu app estará disponible 24/7, pero si no se usa por 3 meses, se desactivará
- **Dominio**: Será `TU_USUARIO.pythonanywhere.com` (no puedes usar dominio personalizado en plan gratuito)
- **Base de datos**: SQLite es suficiente para pruebas, pero tiene límite de 512MB
- **Actualizaciones**: Para actualizar el código:
  ```bash
  cd ~/las-gilces-tourism
  git pull  # Si usas Git
  python manage.py collectstatic --noinput
  # Luego recarga la app desde el dashboard Web
  ```

---

## 🎓 Recursos Adicionales

- [Documentación oficial de PythonAnywhere](https://help.pythonanywhere.com/)
- [Guía de Django en PythonAnywhere](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/)
- [Foro de ayuda](https://www.pythonanywhere.com/forums/)

---

## 🆘 ¿Necesitas Ayuda?

Si encuentras problemas:
1. Revisa los logs de error en PythonAnywhere
2. Verifica que todos los pasos se hayan completado
3. Consulta la documentación oficial
4. Pregunta en el foro de PythonAnywhere

¡Buena suerte con tu despliegue! 🚀
