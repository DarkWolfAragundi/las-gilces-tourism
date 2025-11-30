from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import (
    Category, Service, ServiceImage, Package, Booking, Ticket,
    BlogPost, GalleryItem, Page, ContactMessage
)
from .utils import generate_qr_code


# Inline admin for service images
class ServiceImageInline(admin.TabularInline):
    model = ServiceImage
    extra = 1
    fields = ['image', 'caption', 'order', 'image_preview']
    readonly_fields = ['image_preview']
    
    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="max-height: 100px;" />')
        return "-"
    image_preview.short_description = "Vista Previa"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon', 'service_count', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    
    def service_count(self, obj):
        return obj.services.count()
    service_count.short_description = "Servicios"


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'duration', 'capacity', 'is_active', 'featured', 'image_preview']
    list_filter = ['category', 'is_active', 'featured', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active', 'featured']
    inlines = [ServiceImageInline]
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('category', 'name', 'slug', 'short_description', 'description')
        }),
        ('Detalles', {
            'fields': ('price', 'duration', 'capacity', 'image')
        }),
        ('Opciones', {
            'fields': ('is_active', 'featured')
        }),
    )
    
    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="max-height: 50px;" />')
        return "-"
    image_preview.short_description = "Imagen"


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ['name', 'days', 'nights', 'price', 'is_active', 'featured', 'created_at']
    list_filter = ['is_active', 'featured', 'days']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active', 'featured']
    filter_horizontal = ['services']
    
    fieldsets = (
        ('Información Básica', {
            'fields': ('name', 'slug', 'description', 'image')
        }),
        ('Servicios', {
            'fields': ('services',)
        }),
        ('Duración y Precio', {
            'fields': ('days', 'nights', 'price')
        }),
        ('Opciones', {
            'fields': ('is_active', 'featured')
        }),
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['booking_id', 'get_full_name', 'email', 'start_date', 'total_participants', 'total_price', 'status', 'created_at', 'has_ticket']
    list_filter = ['status', 'start_date', 'created_at']
    search_fields = ['booking_id', 'first_name', 'last_name', 'email', 'phone']
    readonly_fields = ['booking_id', 'created_at', 'updated_at']
    date_hierarchy = 'start_date'
    
    fieldsets = (
        ('Información del Cliente', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Detalles de la Reserva', {
            'fields': ('booking_id', 'package', 'custom_services', 'start_date', 'end_date')
        }),
        ('Participantes', {
            'fields': ('adults', 'children')
        }),
        ('Precio y Estado', {
            'fields': ('total_price', 'status', 'notes')
        }),
        ('Fechas del Sistema', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    filter_horizontal = ['custom_services']
    
    def total_participants(self, obj):
        return obj.get_total_participants()
    total_participants.short_description = "Participantes"
    
    def has_ticket(self, obj):
        try:
            if obj.ticket:
                return format_html('<span style="color: green;">✓ Sí</span>')
        except:
            return format_html('<span style="color: red;">✗ No</span>')
    has_ticket.short_description = "Boleto"
    
    actions = ['generate_tickets', 'mark_as_confirmed']
    
    def generate_tickets(self, request, queryset):
        count = 0
        for booking in queryset:
            if not hasattr(booking, 'ticket'):
                ticket = Ticket.objects.create(booking=booking)
                generate_qr_code(ticket)
                ticket.save()
                count += 1
        self.message_user(request, f'{count} boleto(s) generado(s) exitosamente.')
    generate_tickets.short_description = "Generar boletos para reservas seleccionadas"
    
    def mark_as_confirmed(self, request, queryset):
        updated = queryset.update(status='confirmed')
        self.message_user(request, f'{updated} reserva(s) marcada(s) como confirmada(s).')
    mark_as_confirmed.short_description = "Marcar como confirmado"


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['ticket_number', 'booking_link', 'customer_name', 'is_validated', 'validated_at', 'qr_preview', 'created_at']
    list_filter = ['is_validated', 'created_at', 'validated_at']
    search_fields = ['ticket_number', 'booking__first_name', 'booking__last_name', 'booking__email']
    readonly_fields = ['ticket_number', 'qr_code_display', 'created_at', 'booking_details']
    
    fieldsets = (
        ('Información del Boleto', {
            'fields': ('ticket_number', 'booking', 'booking_details')
        }),
        ('Código QR', {
            'fields': ('qr_code', 'qr_code_display')
        }),
        ('Validación', {
            'fields': ('is_validated', 'validated_at', 'validated_by')
        }),
    )
    
    def customer_name(self, obj):
        return obj.booking.get_full_name()
    customer_name.short_description = "Cliente"
    
    def booking_link(self, obj):
        url = reverse('admin:tourism_booking_change', args=[obj.booking.id])
        return format_html('<a href="{}">{}</a>', url, obj.booking.booking_id)
    booking_link.short_description = "Reserva"
    
    def qr_preview(self, obj):
        if obj.qr_code:
            return mark_safe(f'<img src="{obj.qr_code.url}" style="max-height: 50px;" />')
        return "-"
    qr_preview.short_description = "QR"
    
    def qr_code_display(self, obj):
        if obj.qr_code:
            return mark_safe(f'<img src="{obj.qr_code.url}" style="max-width: 300px;" />')
        return "No generado"
    qr_code_display.short_description = "Código QR"
    
    def booking_details(self, obj):
        booking = obj.booking
        html = f"""
        <div style="padding: 10px; background: #f8f9fa; border-radius: 5px;">
            <p><strong>Cliente:</strong> {booking.get_full_name()}</p>
            <p><strong>Email:</strong> {booking.email}</p>
            <p><strong>Teléfono:</strong> {booking.phone}</p>
            <p><strong>Fecha:</strong> {booking.start_date}</p>
            <p><strong>Participantes:</strong> {booking.adults} adultos, {booking.children} niños</p>
            <p><strong>Total:</strong> ${booking.total_price}</p>
        </div>
        """
        return mark_safe(html)
    booking_details.short_description = "Detalles de la Reserva"


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'is_published', 'published_date', 'created_at']
    list_filter = ['is_published', 'published_date', 'created_at']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_date'
    
    fieldsets = (
        ('Contenido', {
            'fields': ('title', 'slug', 'excerpt', 'content', 'image')
        }),
        ('Publicación', {
            'fields': ('author', 'is_published', 'published_date')
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not obj.author:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'item_type', 'category', 'is_active', 'order', 'preview']
    list_filter = ['item_type', 'category', 'is_active']
    search_fields = ['title', 'description']
    list_editable = ['is_active', 'order']
    
    def preview(self, obj):
        if obj.item_type == 'photo' and obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="max-height: 50px;" />')
        elif obj.item_type == 'video' and obj.video_url:
            return format_html('<a href="{}" target="_blank">Ver video</a>', obj.video_url)
        return "-"
    preview.short_description = "Vista Previa"


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'is_active', 'show_in_menu', 'order']
    list_filter = ['is_active', 'show_in_menu']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['is_active', 'show_in_menu', 'order']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['name', 'email', 'phone', 'subject', 'message', 'created_at']
    list_editable = ['is_read']
    
    def has_add_permission(self, request):
        return False
