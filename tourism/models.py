from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MinLengthValidator, RegexValidator
import uuid
from datetime import datetime


class Category(models.Model):
    """Categories for tourism services (e.g., Tours, Lodging, Gastronomy)"""
    name = models.CharField(max_length=100, verbose_name="Nombre")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True, verbose_name="Descripción")
    icon = models.CharField(max_length=50, blank=True, help_text="Font Awesome icon class")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['name']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name


class Service(models.Model):
    """Individual tourism services and activities"""
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='services', verbose_name="Categoría")
    name = models.CharField(max_length=200, verbose_name="Nombre del Servicio")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(verbose_name="Descripción")
    short_description = models.CharField(max_length=250, blank=True, verbose_name="Descripción Corta")
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], verbose_name="Precio (USD)")
    duration = models.CharField(max_length=100, blank=True, verbose_name="Duración", help_text="Ej: 2 horas, Medio día, 1 día")
    capacity = models.PositiveIntegerField(default=10, verbose_name="Capacidad máxima")
    image = models.ImageField(upload_to='services/', blank=True, null=True, verbose_name="Imagen Principal")
    is_active = models.BooleanField(default=True, verbose_name="Activo")
    featured = models.BooleanField(default=False, verbose_name="Destacado")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Servicio"
        verbose_name_plural = "Servicios"
        ordering = ['-featured', 'name']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        if not self.short_description:
            self.short_description = self.description[:250]
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name} - ${self.price}"


class ServiceImage(models.Model):
    """Additional images for services"""
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='images', verbose_name="Servicio")
    image = models.ImageField(upload_to='services/', verbose_name="Imagen")
    caption = models.CharField(max_length=200, blank=True, verbose_name="Descripción")
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        verbose_name = "Imagen de Servicio"
        verbose_name_plural = "Imágenes de Servicios"
        ordering = ['order']
    
    def __str__(self):
        return f"Imagen para {self.service.name}"


class Package(models.Model):
    """Pre-made tourism packages"""
    name = models.CharField(max_length=200, verbose_name="Nombre del Paquete")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    description = models.TextField(verbose_name="Descripción")
    services = models.ManyToManyField(Service, related_name='packages', verbose_name="Servicios Incluidos")
    days = models.PositiveIntegerField(default=1, verbose_name="Días")
    nights = models.PositiveIntegerField(default=0, verbose_name="Noches")
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], verbose_name="Precio Base (USD)")
    image = models.ImageField(upload_to='packages/', blank=True, null=True, verbose_name="Imagen")
    is_active = models.BooleanField(default=True, verbose_name="Activo")
    featured = models.BooleanField(default=False, verbose_name="Destacado")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Paquete Turístico"
        verbose_name_plural = "Paquetes Turísticos"
        ordering = ['-featured', 'name']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.name} ({self.days}D/{self.nights}N)"


class Booking(models.Model):
    """Customer bookings for tourism packages"""
    STATUS_CHOICES = [
        ('pending', 'Pendiente'),
        ('confirmed', 'Confirmado'),
        ('cancelled', 'Cancelado'),
        ('completed', 'Completado'),
    ]
    
    # Unique identifier
    booking_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True, verbose_name="ID de Reserva")
    
    # Customer information
    first_name = models.CharField(max_length=100, verbose_name="Nombre")
    last_name = models.CharField(max_length=100, verbose_name="Apellido")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, verbose_name="Teléfono")
    identification_number = models.CharField(
        max_length=10, 
        verbose_name="Cédula/Pasaporte", 
        validators=[
            MinLengthValidator(10), 
            RegexValidator(r'^\d{10}$', 'El número debe contener 10 dígitos.')
        ]
    )
    
    # Booking details
    package = models.ForeignKey(Package, on_delete=models.SET_NULL, null=True, blank=True, related_name='bookings', verbose_name="Paquete")
    custom_services = models.ManyToManyField(Service, blank=True, related_name='bookings', verbose_name="Servicios Personalizados")
    
    # Dates and participants
    start_date = models.DateField(verbose_name="Fecha de Inicio")
    end_date = models.DateField(blank=True, null=True, verbose_name="Fecha de Fin")
    adults = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)], verbose_name="Adultos")
    children = models.PositiveIntegerField(default=0, verbose_name="Niños")
    
    # Pricing
    total_price = models.DecimalField('Precio Total', max_digits=10, decimal_places=2)
    
    # Status and notes
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Estado")
    notes = models.TextField(blank=True, verbose_name="Notas Adicionales")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Reserva")
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Reserva"
        verbose_name_plural = "Reservas"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Reserva {self.booking_id} - {self.first_name} {self.last_name}"
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    
    def get_total_participants(self):
        return self.adults + self.children
    
    def get_booking_number(self):
        """Generate a short, friendly booking reference number"""
        # Use the first 8 characters of the UUID
        short_id = str(self.booking_id).split('-')[0].upper()
        return f"LG-{short_id}"


class Ticket(models.Model):
    """Digital tickets with QR codes for bookings"""
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE, related_name='ticket', verbose_name="Reserva")
    ticket_number = models.CharField(max_length=20, unique=True, editable=False, verbose_name="Número de Boleto")
    qr_code = models.ImageField(upload_to='qr_codes/', blank=True, null=True, verbose_name="Código QR")
    
    # Validation
    is_validated = models.BooleanField(default=False, verbose_name="Validado")
    validated_at = models.DateTimeField(blank=True, null=True, verbose_name="Fecha de Validación")
    validated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Validado por")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Boleto"
        verbose_name_plural = "Boletos"
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.ticket_number:
            # Generate unique ticket number
            timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
            self.ticket_number = f"LG{timestamp}{str(self.booking.booking_id)[:6].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Boleto {self.ticket_number}"


class BlogPost(models.Model):
    """Blog posts for news, events, and community updates"""
    title = models.CharField(max_length=200, verbose_name="Título")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    content = models.TextField(verbose_name="Contenido")
    excerpt = models.TextField(blank=True, verbose_name="Extracto", max_length=300)
    image = models.ImageField(upload_to='blog/', blank=True, null=True, verbose_name="Imagen Destacada")
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Autor")
    
    is_published = models.BooleanField(default=False, verbose_name="Publicado")
    published_date = models.DateTimeField(blank=True, null=True, verbose_name="Fecha de Publicación")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Publicación"
        verbose_name_plural = "Blog / Noticias"
        ordering = ['-published_date', '-created_at']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        if not self.excerpt:
            self.excerpt = self.content[:300]
        if self.is_published and not self.published_date:
            self.published_date = datetime.now()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title


class GalleryItem(models.Model):
    """Photos and videos for the multimedia gallery"""
    ITEM_TYPE_CHOICES = [
        ('photo', 'Fotografía'),
        ('video', 'Video'),
    ]
    
    CATEGORY_CHOICES = [
        ('nature', 'Naturaleza'),
        ('activities', 'Actividades'),
        ('gastronomy', 'Gastronomía'),
        ('community', 'Comunidad'),
        ('lodging', 'Alojamiento'),
        ('other', 'Otro'),
    ]
    
    title = models.CharField(max_length=200, verbose_name="Título")
    description = models.TextField(blank=True, verbose_name="Descripción")
    item_type = models.CharField(max_length=10, choices=ITEM_TYPE_CHOICES, default='photo', verbose_name="Tipo")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other', verbose_name="Categoría")
    
    # For photos
    image = models.ImageField(upload_to='gallery/', blank=True, null=True, verbose_name="Imagen")
    
    # For videos (YouTube, Vimeo URL)
    video_url = models.URLField(blank=True, verbose_name="URL del Video")
    
    order = models.PositiveIntegerField(default=0, verbose_name="Orden")
    is_active = models.BooleanField(default=True, verbose_name="Activo")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Elemento de Galería"
        verbose_name_plural = "Galería Multimedia"
        ordering = ['order', '-created_at']
    
    def __str__(self):
        return f"{self.title} ({self.get_item_type_display()})"


class Page(models.Model):
    """Dynamic content pages (About, History, etc.)"""
    title = models.CharField(max_length=200, verbose_name="Título")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="URL")
    content = models.TextField(verbose_name="Contenido")
    image = models.ImageField(upload_to='pages/', blank=True, null=True, verbose_name="Imagen")
    
    is_active = models.BooleanField(default=True, verbose_name="Activo")
    show_in_menu = models.BooleanField(default=True, verbose_name="Mostrar en Menú")
    order = models.PositiveIntegerField(default=0, verbose_name="Orden en Menú")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Página"
        verbose_name_plural = "Páginas"
        ordering = ['order', 'title']
    
    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    """Contact form submissions"""
    name = models.CharField(max_length=100, verbose_name="Nombre")
    email = models.EmailField(verbose_name="Email")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Teléfono")
    subject = models.CharField(max_length=200, verbose_name="Asunto")
    message = models.TextField(verbose_name="Mensaje")
    
    is_read = models.BooleanField(default=False, verbose_name="Leído")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Fecha")
    
    class Meta:
        verbose_name = "Mensaje de Contacto"
        verbose_name_plural = "Mensajes de Contacto"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.subject}"
