from django import forms
from .models import Booking, ContactMessage, Service
from django.core.validators import EmailValidator


class PackageBuilderForm(forms.Form):
    """Form for building custom tourism packages"""
    
    # Services selection
    services = forms.ModelMultipleChoiceField(
        queryset=Service.objects.filter(is_active=True),
        widget=forms.CheckboxSelectMultiple,
        required=True,
        label="Servicios"
    )
    
    # Dates
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        required=True,
        label="Fecha de Inicio"
    )
    
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        required=False,
        label="Fecha de Fin (opcional)"
    )
    
    # Participants
    adults = forms.IntegerField(
        min_value=1,
        max_value=20,
        initial=1,
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        label="Adultos"
    )
    
    children = forms.IntegerField(
        min_value=0,
        max_value=20,
        initial=0,
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        label="Niños"
    )
    
    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        
        if end_date and start_date and end_date < start_date:
            raise forms.ValidationError("La fecha de fin debe ser posterior a la fecha de inicio")
        
        return cleaned_data


class BookingForm(forms.ModelForm):
    """Form for creating bookings"""
    
    class Meta:
        model = Booking
        fields = ['first_name', 'last_name', 'email', 'phone', 'identification_number', 'start_date', 'end_date', 'adults', 'children', 'notes']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu nombre'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu apellido'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'tu@email.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+593 XXX XXX XXX'}),
            'identification_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Cédula o Pasaporte (10 dígitos)', 'minlength': '10', 'maxlength': '10', 'pattern': '\\d{10}'}),
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'adults': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'children': forms.NumberInput(attrs={'class': 'form-control', 'min': '0'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Requisitos especiales, preferencias alimentarias, etc.'}),
        }
        labels = {
            'first_name': 'Nombre',
            'last_name': 'Apellido',
            'email': 'Email',
            'phone': 'Teléfono',
            'identification_number': 'Cédula / Pasaporte',
            'start_date': 'Fecha de Inicio',
            'end_date': 'Fecha de Fin (opcional)',
            'adults': 'Adultos',
            'children': 'Niños',
            'notes': 'Notas Adicionales',
        }

    def clean_identification_number(self):
        data = self.cleaned_data['identification_number']
        if not data.isdigit():
            raise forms.ValidationError("La cédula debe contener solo números.")
        if len(data) != 10:
            raise forms.ValidationError("La cédula debe tener exactamente 10 dígitos.")
        return data


class ContactForm(forms.ModelForm):
    """Form for contact messages"""
    
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Tu nombre completo'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'tu@email.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+593 XXX XXX XXX'}),
            'subject': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Asunto de tu mensaje'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Escribe tu mensaje aquí...'}),
        }
        labels = {
            'name': 'Nombre',
            'email': 'Email',
            'phone': 'Teléfono (opcional)',
            'subject': 'Asunto',
            'message': 'Mensaje',
        }


class QRValidationForm(forms.Form):
    """Form for validating QR codes"""
    
    qr_data = forms.CharField(
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Pega aquí los datos del código QR'}),
        label="Datos del Código QR",
        help_text="Escanea el código QR y pega los datos aquí"
    )


class BookingLookupForm(forms.Form):
    """Form for looking up bookings by identification number and email"""
    
    identification_number = forms.CharField(
        max_length=10,
        min_length=10,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingresa tu cédula (10 dígitos)',
            'minlength': '10',
            'maxlength': '10',
            'pattern': r'\d{10}'
        }),
        label="Número de Cédula",
        help_text="Ingresa tu número de cédula"
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'tu@email.com'
        }),
        label="Email",
        help_text="Ingresa el email que usaste al hacer la reserva"
    )
    
    def clean_identification_number(self):
        data = self.cleaned_data['identification_number']
        if not data.isdigit():
            raise forms.ValidationError("La cédula debe contener solo números.")
        if len(data) != 10:
            raise forms.ValidationError("La cédula debe tener exactamente 10 dígitos.")
        return data
