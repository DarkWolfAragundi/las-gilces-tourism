# 🎯 CONFIGURACIÓN RÁPIDA - CORREO DE PRUEBAS

## ✉️ Configuración para darkwolfaragundi@gmail.com

### 📋 Resumen
- **Correo Admin/Contacto:** darkwolfaragundi@gmail.com
- **Función:** Recibir TODAS las notificaciones (contacto, reservas, boletos)
- **Método:** BCC (Copia Oculta) - Los clientes NO verán este correo

---

## 🚀 Pasos de Configuración

### 1️⃣ Crear Contraseña de Aplicación de Gmail

1. Ve a: https://myaccount.google.com/security
2. Busca **"Verificación en 2 pasos"** y actívala
3. Una vez activada, busca **"Contraseñas de aplicaciones"**
4. Selecciona:
   - Aplicación: **Correo**
   - Dispositivo: **Computadora con Windows**
5. Haz clic en "Generar"
6. **Copia la contraseña** (16 caracteres sin espacios)

### 2️⃣ Crear archivo .env

Crea un archivo llamado `.env` en la raíz del proyecto con este contenido:

```env
# Django Settings
SECRET_KEY=django-insecure-dev-key-change-in-production-12345
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_NAME=las_gilces_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# ⬇️ CONFIGURACIÓN DE CORREO ⬇️
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=darkwolfaragundi@gmail.com
EMAIL_HOST_PASSWORD=AQUI-TU-CONTRASEÑA-DE-16-CARACTERES
DEFAULT_FROM_EMAIL=Las Gilces <noreply@lasgilces.com>
CONTACT_EMAIL=darkwolfaragundi@gmail.com
```

**⚠️ Importante:** Reemplaza `AQUI-TU-CONTRASEÑA-DE-16-CARACTERES` con la contraseña que generaste.

### 3️⃣ Reiniciar el Servidor

Después de crear el archivo `.env`, reinicia el servidor Django para que tome los cambios:

```bash
# Detén el servidor actual (Ctrl+C)
# Luego vuelve a iniciarlo:
python manage.py runserver
```

---

## ✅ ¿Qué Correos Recibirás?

### Como Administrador (darkwolfaragundi@gmail.com):

1. **Formulario de Contacto:**
   - ✉️ Notificación completa del mensaje recibido
   - ℹ️ Con todos los datos del cliente

2. **Reservas de Clientes:**
   - 📧 Copia BCC de la confirmación de reserva
   - 🎫 Copia BCC del boleto con QR code

### Como Cliente (el que hace la reserva):
- ✉️ Confirmación de su reserva
- 🎫 Boleto digital con código QR

**Nota:** El cliente NO verá que se envía copia al admin (BCC = Blind Carbon Copy)

---

## 🧪 Prueba el Sistema

### Opción 1: Modo Consola (Sin enviar correos reales)

Para ver los correos en la terminal sin enviarlos:

En `.env` cambia:
```env
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

### Opción 2: Envío Real de Correos

Para enviar correos reales:
```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
```

**Prueba:**
1. Ve a http://localhost:8000/contacto/
2. Llena el formulario
3. Revisa tu bandeja de entrada en darkwolfaragundi@gmail.com

---

## 📊 Sistema de Notificaciones Implementado

| Evento | Cliente Recibe | Admin Recibe |
|--------|----------------|--------------|
| **Formulario Contacto** | Confirmación automática | Notificación con mensaje completo |
| **Nueva Reserva** | Confirmación de reserva | Copia BCC de confirmación |
| **Generación Boleto** | Boleto con QR code | Copia BCC del boleto |

---

## ⚠️ Solución de Problemas

### "Authentication failed"
- ✅ Verifica que uses la **contraseña de aplicación** (16 caracteres)
- ✅ NO uses tu contraseña normal de Gmail
- ✅ Activa la verificación en 2 pasos primero

### "Connection refused"  
- ✅ Verifica tu conexión a Internet
- ✅ Algunos antivirus pueden bloquear el puerto 587
- ✅ Intenta desactivar temporalmente el firewall

### Correos no llegan
- ✅ Revisa la carpeta de SPAM
- ✅ Verifica que el archivo `.env` esté en la raíz del proyecto
- ✅ Reinicia el servidor después de crear/modificar `.env`

---

## 📝 Archivos del Sistema

- `las_gilces/settings.py` - CONTACT_EMAIL configurado
- `tourism/utils.py` - Funciones de envío con BCC
- `tourism/views.py` - Vista de contacto actualizada
- `tourism/templates/emails/` - Plantillas HTML de correos

---

## 🔐 Seguridad

- ⚠️ **NUNCA** compartas tu contraseña de aplicación
- ⚠️ El archivo `.env` NO se sube a Git (está en `.gitignore`)
- ✅ Puedes revocar la contraseña de aplicación cuando quieras desde Google

---

**¡Listo! Ahora recibirás todas las notificaciones en darkwolfaragundi@gmail.com** 🎉
