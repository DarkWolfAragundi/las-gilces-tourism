"""
Utility functions for Las Gilces Tourism website
"""
import qrcode
from io import BytesIO
from django.core.files import File
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
import json


import os

def generate_qr_code(ticket):
    """
    Generate QR code for a ticket
    Returns the QR code image file
    """
    booking = ticket.booking
    
    # Build formatted string for QR
    qr_lines = []
    qr_lines.append(f"RESERVA: {booking.booking_id}")
    qr_lines.append(f"CLIENTE: {booking.get_full_name()}")
    qr_lines.append(f"FECHA: {booking.start_date.strftime('%d/%m/%Y')}")
    qr_lines.append(f"PERSONAS: {booking.adults} ADL / {booking.children} NIÑ")
    qr_lines.append("-" * 20)
    qr_lines.append("SERVICIOS:")
    
    if booking.package:
        qr_lines.append(f"{booking.package.name} - ${booking.package.price}")
        
    for service in booking.custom_services.all():
        qr_lines.append(f"{service.name} - ${service.price}")
        
    qr_lines.append("-" * 20)
    qr_lines.append(f"TOTAL: ${booking.total_price}")
    
    # Join with newlines
    qr_string = "\n".join(qr_lines)
    
    # Create QR code
    qr = qrcode.QRCode(
        version=None, # Auto size
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_string)
    qr.make(fit=True)
    
    # Create image
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save to BytesIO
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    
    # Create Django file
    filename = f'qr_{ticket.ticket_number}.png'
    ticket.qr_code.save(filename, File(buffer), save=False)
    
    return ticket


def generate_ticket_pdf(ticket):
    """
    Generate PDF ticket using xhtml2pdf
    """
    from xhtml2pdf import pisa
    from django.template.loader import get_template
    
    template_path = 'tourism/ticket_pdf.html'
    
    # Get services
    services = []
    if ticket.booking.package:
        services.append({
            'name': f"Paquete: {ticket.booking.package.name}",
            'description': ticket.booking.package.description,
            'price': ticket.booking.package.price
        })
        
    for service in ticket.booking.custom_services.all():
        services.append({
            'name': service.name,
            'description': service.short_description,
            'price': service.price
        })
    
    # Absolute path for logo
    logo_path = os.path.join(settings.BASE_DIR, 'tourism', 'static', 'images', 'logo.png')
    
    context = {
        'ticket': ticket,
        'booking': ticket.booking,
        'services': services,
        'site_name': settings.SITE_NAME,
        'pagesize': 'A4',
        'logo_path': logo_path,
    }
    
    # Create a Django response
    response = BytesIO()
    
    template = get_template(template_path)
    html = template.render(context)
    
    # Create PDF
    pisa_status = pisa.CreatePDF(
       html, dest=response
    )
    
    if pisa_status.err:
        return None
        
    return response.getvalue()


def send_booking_confirmation_email(booking):
    """
    Send booking confirmation email to customer and BCC to admin
    """
    subject = f'Confirmación de Reserva - Las Gilces (#{booking.booking_id})'
    
    context = {
        'booking': booking,
        'site_name': settings.SITE_NAME,
    }
    
    # Render email template
    html_message = render_to_string('emails/booking_confirmation.html', context)
    plain_message = render_to_string('emails/booking_confirmation.txt', context)
    
    try:
        from django.core.mail import EmailMessage
        import socket
        
        # Set socket timeout to 5 seconds to fail fast
        old_timeout = socket.getdefaulttimeout()
        socket.setdefaulttimeout(5)
        
        try:
            email = EmailMessage(
                subject=subject,
                body=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[booking.email],
                bcc=[settings.CONTACT_EMAIL],  # Copia oculta al admin
            )
            email.content_subtype = "html"
            email.body = html_message
            email.send(fail_silently=False)
            return True
        finally:
            socket.setdefaulttimeout(old_timeout)
    except Exception as e:
        print(f"Error sending email: {e}")
        return False


def send_ticket_email(ticket):
    """
    Send ticket email with QR code to customer and BCC to admin
    """
    booking = ticket.booking
    subject = f'Tu Boleto - Las Gilces (#{ticket.ticket_number})'
    
    context = {
        'ticket': ticket,
        'booking': booking,
        'site_name': settings.SITE_NAME,
    }
    
    # Render email template
    html_message = render_to_string('emails/ticket.html', context)
    plain_message = render_to_string('emails/ticket.txt', context)
    
    try:
        from django.core.mail import EmailMessage
        import socket
        
        # Set socket timeout to 5 seconds to fail fast
        old_timeout = socket.getdefaulttimeout()
        socket.setdefaulttimeout(5)
        
        try:
            email = EmailMessage(
                subject=subject,
                body=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[booking.email],
                bcc=[settings.CONTACT_EMAIL],  # Copia oculta al admin
            )
            email.content_subtype = "html"
            email.body = html_message
            email.send(fail_silently=False)
            return True
        finally:
            socket.setdefaulttimeout(old_timeout)
    except Exception as e:
        print(f"Error sending ticket email: {e}")
        return False


def send_contact_email(contact):
    """
    Send notification email when contact form is submitted
    Sends copy to site admin and confirmation to user
    """
    # Email to admin
    admin_subject = f'Nuevo Mensaje de Contacto - {contact.name}'
    admin_context = {
        'contact': contact,
        'site_name': settings.SITE_NAME,
    }
    
    admin_html = render_to_string('emails/contact_notification.html', admin_context)
    admin_plain = f"""
Nuevo mensaje de contacto recibido:

De: {contact.name}
Email: {contact.email}
Teléfono: {contact.phone or 'No proporcionado'}
Asunto: {contact.subject}

Mensaje:
{contact.message}

---
Las Gilces Tourism
    """
    
    # Send to admin
    try:
        send_mail(
            subject=admin_subject,
            message=admin_plain,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_EMAIL],
            html_message=admin_html,
            fail_silently=False,
        )
    except Exception as e:
        print(f"Error sending admin notification: {e}")
    
    # Confirmation email to user
    user_subject = 'Gracias por contactarnos - Las Gilces'
    user_context = {
        'contact': contact,
        'site_name': settings.SITE_NAME,
    }
    
    user_html = render_to_string('emails/contact_confirmation.html', user_context)
    user_plain = f"""
Hola {contact.name},

Gracias por contactarnos. Hemos recibido tu mensaje y te responderemos pronto.

Tu mensaje:
{contact.message}

Si tienes alguna pregunta urgente, no dudes en llamarnos o visitarnos.

Saludos cordiales,
Equipo Las Gilces
    """
    
    # Send to user
    try:
        send_mail(
            subject=user_subject,
            message=user_plain,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[contact.email],
            html_message=user_html,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending user confirmation: {e}")
        return False


def calculate_package_price(services, adults, children):
    """
    Calculate total price for a custom package
    """
    from decimal import Decimal
    
    total = Decimal('0.00')
    
    for service in services:
        # Base price per adult
        total += service.price * adults
        
        # Children usually get 50% discount
        if children > 0:
            total += (service.price * Decimal('0.5')) * children
    
    return total


def validate_ticket_qr(qr_data):
    """
    Validate a ticket QR code
    Returns (ticket, error_message) tuple
    """
    from .models import Ticket
    import json
    
    try:
        # Try to parse as JSON first
        try:
            data = json.loads(qr_data)
            ticket_number = data.get('ticket_number')
        except:
            # If not JSON, try to extract ticket number from plain text
            lines = qr_data.split('\n')
            ticket_number = None
            for line in lines:
                if 'RESERVA:' in line:
                    ticket_number = line.split('RESERVA:')[1].strip()
                    break
        
        if not ticket_number:
            return None, "Código QR inválido: no se encontró número de boleto"
        
        # Find ticket
        try:
            ticket = Ticket.objects.get(ticket_number=ticket_number)
        except Ticket.DoesNotExist:
            return None, f"Boleto {ticket_number} no encontrado"
        
        # Check if already validated
        if ticket.is_validated:
            return ticket, f"Advertencia: Este boleto ya fue validado el {ticket.validated_at.strftime('%d/%m/%Y %H:%M')}"
        
        return ticket, None
        
    except Exception as e:
        return None, f"Error al validar QR: {str(e)}"
