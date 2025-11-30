from django.urls import path
from . import views

app_name = 'tourism'

urlpatterns = [
    # Homepage
    path('', views.home, name='home'),
    
    # Services
    path('servicios/', views.services, name='services'),
    path('servicios/<slug:slug>/', views.service_detail, name='service_detail'),
    
    # Packages
    path('paquetes/', views.packages, name='packages'),
    path('paquetes/<slug:slug>/', views.package_detail, name='package_detail'),
    
    # Package Builder
    path('armar-paquete/', views.package_builder, name='package_builder'),
    
    # Bookings
    path('reservar/', views.booking_create, name='booking_create'),
    path('confirmacion/<uuid:booking_id>/', views.booking_confirmation, name='booking_confirmation'),
    path('mis-reservas/', views.booking_lookup, name='booking_lookup'),
    path('boleto/<int:ticket_id>/pdf/', views.download_ticket_pdf, name='download_ticket_pdf'),
    
    # Gallery
    path('galeria/', views.gallery, name='gallery'),
    
    # Blog
    path('blog/', views.blog, name='blog'),
    path('blog/<slug:slug>/', views.blog_detail, name='blog_detail'),
    
    # Contact
    path('contacto/', views.contact, name='contact'),
    
    # Ticket Validator
    path('validador/', views.ticket_validator, name='ticket_validator'),
    
    # AJAX endpoints
    path('api/calcular-precio/', views.calculate_price_ajax, name='calculate_price_ajax'),
    
    # Dynamic pages (e.g., About, History)
    path('pagina/<slug:slug>/', views.page_detail, name='page_detail'),
]
