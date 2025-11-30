# 📧 Guía de Configuración de Correo Electrónico

Esta guía te ayudará a configurar el envío de correos electrónicos para tu sitio web de Las Gilces.

## ✅ Funcionalidades de Correo Implementadas

1. **Formulario de Contacto:**
   - Notificación al administrador cuando alguien envía un mensaje
   - Confirmación automática al usuario

2. **Sistema de Reservas:**
   - Confirmación de reserva al cliente
   - Envío de boleto digital con código QR

## 🔧 Configuración de Gmail (Recomendado)

### Paso 1: Crear una Contraseña de Aplicación

1. Ve a tu cuenta de Google: https://myaccount.google.com/
2. Haz clic en "Seguridad" en el menú lateral
3. En "Acceso a Google", activa la "Verificación en 2 pasos" (si aún no está activada)
4. Una vez activada, busca "Contraseñas de aplicaciones"
5. Selecciona "Correo" y "Computadora con Windows"
6. Copia la contraseña generada (16 caracteres sin espacios)

### Paso 2: Configurar el Archivo .env

El archivo `.env` está en la raíz del proyecto. Como está protegido por gitignore, debes crearlo o editarlo manualmente:

1. **Opción A - Copiar desde el ejemplo:**
   ```bash
   copy .env.example .env
   ```

2. **Opción B - Crear nuevo archivo:**
   Crea un archivo llamado `.env` en `c:\Users\gabri\.gemini\antigravity\scratch\las-gilces-tourism\`

3. **Configurar las siguientes variables:**
   ```env
   # Configuración de Email
   EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
   EMAIL_HOST=smtp.gmail.com
   EMAIL_PORT=587
   EMAIL_USE_TLS=True
   EMAIL_HOST_USER=tu-correo@gmail.com
   EMAIL_HOST_PASSWORD=tu-contraseña-de-aplicacion-de-16-caracteres
   DEFAULT_FROM_EMAIL=Las Gilces <noreply@lasgilces.com>
   ```

   **🔴 Importante:**
   - Usa la contraseña de aplicación de 16 caracteres, NO tu contraseña normal de Gmail
   - El correo en `EMAIL_HOST_USER` debe ser tu Gmail real
   - El `DEFAULT_FROM_EMAIL` es el nombre que aparecerá en los correos

### Paso 3: Configurar Email de Contacto

En el archivo `las_gilces/settings.py` (línea 155), actualiza:
```python
CONTACT_EMAIL = 'tu-email-de-recepcion@gmail.com'
```

Este es el correo donde llegarán las notificaciones del formulario de contacto.

## 🧪 Pruebas

### 1. Probar en Modo Consola (Sin enviar correos reales)

En el archivo `.env`, configura:
```env
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

Los correos se mostrarán en la consola/terminal en lugar de enviarse.

### 2. Probar Envío Real

Una vez configurado todo:

1. Asegúrate de que el servidor esté corriendo:
   ```bash
   python manage.py runserver
   ```

2. Ve a la página de contacto: http://localhost:8000/contacto/

3. Llena el formulario y envía un mensaje

4. Deberías recibir:
   - Un correo en `CONTACT_EMAIL` con el mensaje del usuario
   - El usuario recibirá una confirmación automática

## ⚠️ Solución de Problemas

### Error: "Authentication failed"
- Verifica que hayas activado la verificación en 2 pasos en Google
- Usa la contraseña de aplicación, no tu contraseña normal
- Asegúrate de copiar la contraseña completa (16 caracteres)

### Error: "SMTPSenderRefused"
- Verifica que `EMAIL_HOST_USER` sea una dirección de Gmail válida
- Asegúrate de que el formato de `DEFAULT_FROM_EMAIL` sea correcto

### Los correos no llegan
- Revisa la carpeta de SPAM
- Verifica que `CONTACT_EMAIL` esté correcto en settings.py
- Comprueba la consola del servidor para mensajes de error

### "Connection refused"
- Verifica tu conexión a Internet
- Algunos antivirus/firewalls pueden bloquear el puerto 587
- Intenta con `EMAIL_PORT=465` y `EMAIL_USE_SSL=True` instead of TLS

## 📝 Archivos Modificados

- `tourism/utils.py` - Agregada función `send_contact_email()`
- `tourism/views.py` - Actualizada vista `contact()` para enviar correos
- `tourism/templates/emails/contact_notification.html` - Plantilla para admin
- `tourism/templates/emails/contact_confirmation.html` - Plantilla para usuario

## 🔐 Seguridad

- ⚠️ **NUNCA** subas el archivo `.env` a Git (ya está en `.gitignore`)
- ⚠️ **NUNCA** compartas tu contraseña de aplicación
- ✅ Usa contraseñas de aplicación específicas, no tu contraseña principal
- ✅ En producción, considera usar servicios como SendGrid, Mailgun, o AWS SES

## 🚀 Próximos Pasos

1. Configura tu `.env` con tus credenciales
2. Prueba el formulario de contacto
3. Revisa que lleguen los correos
4. Personaliza las plantillas en `tourism/templates/emails/` según tu marca

---

**¿Necesitas ayuda?** Contacta al equipo de desarrollo.
