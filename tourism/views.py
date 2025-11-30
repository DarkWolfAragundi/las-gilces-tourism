from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_http_methods
from django.core.paginator import Paginator
from .models import (
    Service, Package, Booking, Ticket, BlogPost, 
    GalleryItem, Page, Category
)
from .forms import BookingForm, ContactForm, PackageBuilderForm, QRValidationForm, BookingLookupForm
from .utils import (
    generate_qr_code, send_booking_confirmation_email, 
    send_ticket_email, calculate_package_price, validate_ticket_qr,
    send_contact_email
)
from datetime import datetime


def home(request):
    """Homepage view"""
    # Get main categories for featured section
    main_categories = Category.objects.filter(
        name__in=["Tours y Actividades", "Gastronomía", "Alojamiento"]
    ).order_by('name')
    
    featured_packages = Package.objects.filter(is_active=True, featured=True)[:3]
    latest_posts = BlogPost.objects.filter(is_published=True)[:3]
    gallery_items = GalleryItem.objects.filter(is_active=True, item_type='photo')[:8]
    
    context = {
        'main_categories': main_categories,
        'featured_packages': featured_packages,
        'latest_posts': latest_posts,
        'gallery_items': gallery_items,
    }
    return render(request, 'tourism/index.html', context)


def services(request):
    """Services catalog view"""
    category_slug = request.GET.get('category')
    
    services_list = Service.objects.filter(is_active=True)
    
    if category_slug:
        services_list = services_list.filter(category__slug=category_slug)
    
    categories = Category.objects.all()
    
    paginator = Paginator(services_list, 12)
    page_number = request.GET.get('page')
    services_page = paginator.get_page(page_number)
    
    context = {
        'services': services_page,
        'categories': categories,
        'selected_category': category_slug,
    }
    return render(request, 'tourism/services.html', context)


def service_detail(request, slug):
    """Individual service detail view"""
    service = get_object_or_404(Service, slug=slug, is_active=True)
    related_services = Service.objects.filter(
        category=service.category, 
        is_active=True
    ).exclude(id=service.id)[:3]
    
    context = {
        'service': service,
        'related_services': related_services,
    }
    return render(request, 'tourism/service_detail.html', context)


def packages(request):
    """Tourism packages view"""
    packages_list = Package.objects.filter(is_active=True)
    
    context = {
        'packages': packages_list,
    }
    return render(request, 'tourism/packages.html', context)


def package_detail(request, slug):
    """Individual package detail view"""
    package = get_object_or_404(Package, slug=slug, is_active=True)
    
    # Calculate package info
    total_services = package.services.count()
    
    context = {
        'package': package,
        'total_services': total_services,
    }
    return render(request, 'tourism/package_detail.html', context)


def package_builder(request):
    """Interactive package builder"""
    if request.method == 'POST':
        # Handle package building
        selected_services = request.POST.getlist('services')
        adults = int(request.POST.get('adults', 1))
        children = int(request.POST.get('children', 0))
        
        if selected_services:
            services = Service.objects.filter(id__in=selected_services)
            total_price = calculate_package_price(services, adults, children)
            
            # Store in session for booking
            request.session['custom_package'] = {
                'service_ids': selected_services,
                'adults': adults,
                'children': children,
                'total_price': str(total_price),
            }
            
            return redirect('tourism:booking_create')
    
    # GET request - show builder
    categories = Category.objects.all()
    services = Service.objects.filter(is_active=True)
    
    context = {
        'categories': categories,
        'services': services,
    }
    return render(request, 'tourism/package_builder.html', context)


def booking_create(request):
    """Create a booking"""
    # Get custom package from session if exists
    custom_package = request.session.get('custom_package', {})
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        
        if form.is_valid():
            booking = form.save(commit=False)
            
            # Set total price from session or calculate
            if custom_package:
                booking.total_price = custom_package.get('total_price', 0)
            else:
                booking.total_price = 0
            
            booking.status = 'pending'
            booking.save()
            
            # Add custom services if exists
            if custom_package.get('service_ids'):
                service_ids = custom_package['service_ids']
                services = Service.objects.filter(id__in=service_ids)
                booking.custom_services.set(services)
            
            # Generate ticket with QR code
            ticket = Ticket.objects.create(booking=booking)
            generate_qr_code(ticket)
            ticket.save()
            
            # Send confirmation email (non-blocking)
            # DESACTIVADO TEMPORALMENTE - Email no configurado
            # try:
            #     send_booking_confirmation_email(booking)
            #     send_ticket_email(ticket)
            # except Exception as e:
            #     print(f"Error sending emails: {e}")
            #     # Continue anyway - booking is saved
            
            # Clear session
            if 'custom_package' in request.session:
                del request.session['custom_package']
            
            messages.success(request, '¡Reserva creada exitosamente! Revisa tu email para el boleto.')
            return redirect('tourism:booking_confirmation', booking_id=booking.booking_id)
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        # Pre-fill form with session data
        initial_data = {}
        if custom_package:
            initial_data = {
                'adults': custom_package.get('adults', 1),
                'children': custom_package.get('children', 0),
            }
        form = BookingForm(initial=initial_data)
    
    # Get selected services for display
    selected_services = []
    total_price = 0
    if custom_package.get('service_ids'):
        selected_services = Service.objects.filter(id__in=custom_package['service_ids'])
        total_price = custom_package.get('total_price', 0)
    
    context = {
        'form': form,
        'selected_services': selected_services,
        'total_price': total_price,
        'custom_package': custom_package,
    }
    return render(request, 'tourism/booking_create.html', context)


def booking_confirmation(request, booking_id):
    """Booking confirmation page with ticket"""
    booking = get_object_or_404(Booking, booking_id=booking_id)
    ticket = booking.ticket
    
    context = {
        'booking': booking,
        'ticket': ticket,
    }
    return render(request, 'tourism/booking_confirmation.html', context)


def download_ticket_pdf(request, ticket_id):
    """Download ticket as PDF"""
    ticket = get_object_or_404(Ticket, id=ticket_id)
    
    # Generate PDF
    from .utils import generate_ticket_pdf
    pdf_content = generate_ticket_pdf(ticket)
    
    if pdf_content:
        response = HttpResponse(pdf_content, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="Boleto_{ticket.ticket_number}.pdf"'
        return response
    else:
        messages.error(request, 'Error al generar el PDF del boleto.')
        return redirect('tourism:booking_confirmation', booking_id=ticket.booking.booking_id)


def gallery(request):
    """Multimedia gallery"""
    category = request.GET.get('category', '')
    
    items = GalleryItem.objects.filter(is_active=True)
    
    if category:
        items = items.filter(category=category)
    
    paginator = Paginator(items, 20)
    page_number = request.GET.get('page')
    gallery_page = paginator.get_page(page_number)
    
    # Get categories for filter
    categories = dict(GalleryItem.CATEGORY_CHOICES)
    
    context = {
        'gallery_items': gallery_page,
        'categories': categories,
        'selected_category': category,
    }
    return render(request, 'tourism/gallery.html', context)


def blog(request):
    """Blog listing"""
    posts = BlogPost.objects.filter(is_published=True)
    
    paginator = Paginator(posts, 9)
    page_number = request.GET.get('page')
    posts_page = paginator.get_page(page_number)
    
    context = {
        'posts': posts_page,
    }
    return render(request, 'tourism/blog.html', context)


def blog_detail(request, slug):
    """Blog post detail"""
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    recent_posts = BlogPost.objects.filter(is_published=True).exclude(id=post.id)[:3]
    
    context = {
        'post': post,
        'recent_posts': recent_posts,
    }
    return render(request, 'tourism/blog_detail.html', context)


def page_detail(request, slug):
    """Dynamic pages (About, History, etc.)"""
    page = get_object_or_404(Page, slug=slug, is_active=True)
    
    context = {
        'page': page,
    }
    return render(request, 'tourism/page_detail.html', context)


def contact(request):
    """Contact page"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        
        if form.is_valid():
            contact = form.save()
            
            # Send email notifications
            try:
                send_contact_email(contact)
                messages.success(request, '¡Mensaje enviado exitosamente! Te contactaremos pronto.')
            except Exception as e:
                # Save the message even if email fails
                messages.success(request, '¡Mensaje guardado! Te contactaremos pronto.')
                print(f"Error sending contact email: {e}")
            
            return redirect('tourism:contact')
        else:
            messages.error(request, 'Por favor corrige los errores en el formulario.')
    else:
        form = ContactForm()
    
    context = {
        'form': form,
    }
    return render(request, 'tourism/contact.html', context)


def ticket_validator(request):
    """QR code validator for tour operators"""
    ticket = None
    error_message = None
    
    if request.method == 'POST':
        form = QRValidationForm(request.POST)
        
        if form.is_valid():
            qr_data = form.cleaned_data['qr_data']
            ticket, error_message = validate_ticket_qr(qr_data)
            
            if ticket and not error_message:
                # Mark as validated
                ticket.is_validated = True
                ticket.validated_at = datetime.now()
                if request.user.is_authenticated:
                    ticket.validated_by = request.user
                ticket.save()
                
                messages.success(request, f'Boleto {ticket.ticket_number} validado exitosamente!')
    else:
        form = QRValidationForm()
    
    context = {
        'form': form,
        'ticket': ticket,
        'error_message': error_message,
    }
    return render(request, 'tourism/ticket_validator.html', context)


@require_http_methods(["POST"])
def calculate_price_ajax(request):
    """AJAX endpoint to calculate package price"""
    try:
        service_ids = request.POST.getlist('services[]')
        adults = int(request.POST.get('adults', 1))
        children = int(request.POST.get('children', 0))
        
        if service_ids:
            services = Service.objects.filter(id__in=service_ids)
            total_price = calculate_package_price(services, adults, children)
            
            return JsonResponse({
                'success': True,
                'total_price': float(total_price),
                'adults': adults,
                'children': children,
                'total_participants': adults + children,
            })
        else:
            return JsonResponse({
                'success': False,
                'error': 'No services selected'
            })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        })


def booking_lookup(request):
    """Look up bookings by identification number and email"""
    bookings = []
    searched = False
    
    if request.method == 'POST':
        form = BookingLookupForm(request.POST)
        
        if form.is_valid():
            identification_number = form.cleaned_data['identification_number']
            email = form.cleaned_data['email']
            
            bookings = Booking.objects.filter(
                identification_number=identification_number,
                email=email
            ).order_by('-created_at')
            searched = True
            
            if not bookings:
                messages.info(request, 'No se encontraron reservas con esa combinación de cédula y email.')
    else:
        form = BookingLookupForm()
    
    context = {
        'form': form,
        'bookings': bookings,
        'searched': searched,
    }
    return render(request, 'tourism/booking_lookup.html', context)
