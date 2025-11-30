# Las Gilces Tourism - README

## Descripción
Sitio web de Turismo Comunitario Las Gilces con sistema de reservas, generación de códigos QR y panel de administración Django.

## Características
- 🌿 Sistema completo de gestión de servicios turísticos
- 📦 Constructor interactivo de paquetes personalizados
- 🎫 Generación automática de boletos con código QR único
- 📱 Validador de QR para operadores turísticos
- 📧 Notif icaciones por email
- 🎨 Diseño responsive con colores inspirados en la naturaleza
- 📊 Panel de administración Django completo

## Instalación

### 1. Clonar o descargar el proyecto
```bash
cd C:\Users\gabri\.gemini\antigravity\scratch\las-gilces-tourism
```

### 2. Crear entorno virtual
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno
Copiar `.env.example` a `.env` y configurar:
```bash
copy .env.example .env
```

Editar `.env` con tus configuraciones:
- `SECRET_KEY`: Generar una nueva clave secreta
- Email settings (opcional para desarrollo)
- PostgreSQL settings (opcional, SQLite funciona por defecto)

### 5. Aplicar migraciones
```bash
python manage.py migrate
```

### 6. Crear superusuario
```bash
python manage.py createsuperuser
```

### 7. Crear directorios para archivos
```bash
mkdir media
mkdir media\services
mkdir media\qr_codes
mkdir media\gallery
mkdir media\blog
mkdir static
```

### 8. Ejecutar servidor de desarrollo
```bash
python manage.py runserver
```

Visitar: http://127.0.0.1:8000

## Panel de Administración

Acceder a: http://127.0.0.1:8000/admin

El panel permite gestionar:
- Categorías y Servicios
- Paquetes Turísticos
- Reservas y Boletos
- Blog y Galería
- Páginas dinámicas
- Mensajes de contacto

## Estructura del Proyecto

```
las-gilces-tourism/
├── las_gilces/           # Configuración principal Django
│   ├── settings.py       # Configuración
│   ├── urls.py          # URLs principales
│   └── wsgi.py          # WSGI
├── tourism/             # App principal de turismo
│   ├── models.py        # Modelos de base de datos
│   ├── views.py         # Vistas
│   ├── forms.py         # Formularios
│   ├── admin.py         # Configuración del admin
│   ├── utils.py         # Utilidades (QR, emails)
│   ├── templates/       # Plantillas HTML
│   └── static/          # CSS y JavaScript
├── media/               # Archivos subidos
├── static/              # Archivos estáticos
├── manage.py            # Script de gestión Django
└── requirements.txt     # Dependencias Python
```

## Uso

### Para Administradores

1. **Crear Servicios**: Admin > Servicios > Agregar
   - Subir imágenes
   - Asignar categoría
   - Definir precio y duración

2. **Gestionar Reservas**: Admin > Reservas
   - Ver detalles de reservas
   - Generar boletos (acción masiva)
   - Cambiar estado

3. **Validar Boletos**: Ir a /validador/
   - Escanear código QR
   - Validar servicios

### Para Turistas

1. **Explorar Servicios**: Navegar catálogo por categorías
2. **Armar Paquete**: /armar-paquete/
   - Seleccionar servicios
   - Elegir cantidad de personas
   - Ver precio en tiempo real
3. **Reservar**: Completar formulario
4. **Recibir Boleto**: Email con código QR

## Configuración de PostgreSQL (Producción)

1. Instalar PostgreSQL
2. Crear base de datos:
```sql
CREATE DATABASE las_gilces_db;
```

3. En `settings.py`, descomentar configuración PostgreSQL:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'las_gilces_db',
        # ... resto de configuración
    }
}
```

4. Aplicar migraciones:
```bash
python manage.py migrate
```

## Email Configuration

Para enviar emails reales, configurar en `.env`:
```
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=tu-email@gmail.com
EMAIL_HOST_PASSWORD=tu-app-password
```

## WhatsApp Integration (Opcional)

Para integración WhatsApp Business API, ver documentación en:
- Twilio API
- WhatsApp Business API
- Actualizar `WHATSAPP_NUMBER` en `.env`

## Tecnologías Utilizadas

- **Backend**: Django 4.2
- **Base de Datos**: SQLite (desarrollo) / PostgreSQL (producción)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Fuentes**: Google Fonts (Inter, Playfair Display)
- **Iconos**: Font Awesome 6
- **QR Codes**: qrcode library

## Licencia

Proyecto desarrollado para Las Gilces Turismo Comunitario, Ecuador.

## Soporte

Para soporte técnico, contactar al administrador del sitio.
