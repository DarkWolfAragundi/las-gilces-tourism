import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'las_gilces.settings')
django.setup()

# Test email sending
from django.core.mail import send_mail
from django.conf import settings

print("=" * 50)
print("CONFIGURACIÓN DE EMAIL:")
print("=" * 50)
print(f"EMAIL_BACKEND: {settings.EMAIL_BACKEND}")
print(f"EMAIL_HOST: {settings.EMAIL_HOST}")
print(f"EMAIL_PORT: {settings.EMAIL_PORT}")
print(f"EMAIL_USE_TLS: {settings.EMAIL_USE_TLS}")
print(f"EMAIL_HOST_USER: {settings.EMAIL_HOST_USER}")
print(f"EMAIL_HOST_PASSWORD: {'*' * len(settings.EMAIL_HOST_PASSWORD) if settings.EMAIL_HOST_PASSWORD else 'NO CONFIGURADA'}")
print(f"DEFAULT_FROM_EMAIL: {settings.DEFAULT_FROM_EMAIL}")
print(f"CONTACT_EMAIL: {settings.CONTACT_EMAIL}")
print("=" * 50)

print("\n🧪 Enviando correo de prueba...")

try:
    send_mail(
        subject='Prueba del Sistema - Las Gilces',
        message='Este es un correo de prueba del sistema de reservas Las Gilces.',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[settings.CONTACT_EMAIL],
        fail_silently=False,
    )
    print("✅ ¡Correo enviado exitosamente!")
    print(f"📧 Revisa tu bandeja: {settings.CONTACT_EMAIL}")
except Exception as e:
    print(f"❌ Error al enviar correo:")
    print(f"   Tipo: {type(e).__name__}")
    print(f"   Mensaje: {str(e)}")
    import traceback
    print("\n📋 Detalles completos del error:")
    traceback.print_exc()
