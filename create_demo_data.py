"""
Script para crear datos de demostración para Las Gilces Tourism
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'las_gilces.settings')
django.setup()

from tourism.models import Category, Service

# Crear categorías
print("Creando categorías...")
categories = {
    'tours': 'Tours y Excursiones',
    'gastronomy': 'Gastronomía',
    'lodging': 'Alojamiento',
    'activities': 'Actividades'
}

for slug, name in categories.items():
    category, created = Category.objects.get_or_create(
        slug=slug,
        defaults={'name': name, 'description': f'Servicios de {name.lower()}'}
    )
    if created:
        print(f'✓ Categoría creada: {name}')
    else:
        print(f'- Categoría ya existe: {name}')

# Crear servicios de ejemplo
print("\nCreando servicios...")
services_data = [
    {
        'name': 'Paseo en Bote por el Manglar',
        'category': 'tours',
        'short_description': 'Recorre los manglares en bote y observa la fauna local',
        'description': 'Explora el ecosistema del manglar en un tranquilo paseo en bote. Observa aves, cangrejos y la rica biodiversidad del estuario.',
        'price': 15.00,
        'duration': '2 horas',
        'capacity': 6,
    },
    {
        'name': 'Tour de Pesca Artesanal',
        'category': 'tours',
        'short_description': 'Aprende técnicas de pesca tradicional con pescadores locales',
        'description': 'Acompaña a nuestros pescadores y aprende las técnicas tradicionales de pesca. Incluye todo el equipo necesario.',
        'price': 25.00,
        'duration': '3-4 horas',
        'capacity': 4,
    },
    {
        'name': 'Almuerzo Típico de la Costa',
        'category': 'gastronomy',
        'short_description': 'Degusta platos típicos preparados con productos locales',
        'description': 'Disfruta de un auténtico almuerzo costeño: encocado de pescado, bolón de verde, y más delicias preparadas por la comunidad.',
        'price': 8.00,
        'duration': '1 hora',
        'capacity': 20,
    },
    {
        'name': 'Cabaña Familiar',
        'category': 'lodging',
        'short_description': 'Alojamiento cómodo frente al río',
        'description': 'Cabañas equipadas con todas las comodidades, vista al río, baño privado, ventilador y hamaca.',
        'price': 35.00,
        'duration': 'Por noche',
        'capacity': 4,
    },
    {
        'name': 'Observación de Aves',
        'category': 'activities',
        'short_description': 'Avistamiento de aves con guía especializado',
        'description': 'Recorrido guiado para observar espátulas rosadas, garzas, fragatas y más de 50 especies de aves.',
        'price': 20.00,
        'duration': '2-3 horas',
        'capacity': 8,
    },
    {
        'name': 'Caminata por el Sendero Ecológico',
        'category': 'activities',
        'short_description': 'Explora la flora y fauna del bosque seco tropical',
        'description': 'Caminata interpretativa por el sendero ecológico. Aprende sobre las plantas medicinales y la biodiversidad local.',
        'price': 10.00,
        'duration': '1.5 horas',
        'capacity': 10,
    },
]

for service_data in services_data:
    category_slug = service_data.pop('category')
    category = Category.objects.get(slug=category_slug)
    
    service, created = Service.objects.get_or_create(
        name=service_data['name'],
        defaults={**service_data, 'category': category}
    )
    
    if created:
        print(f'✓ Servicio creado: {service.name} - ${service.price}')
    else:
        print(f'- Servicio ya existe: {service.name}')

print(f"\n{'='*50}")
print(f"Resumen:")
print(f"📁 Total categorías: {Category.objects.count()}")
print(f"🎯 Total servicios: {Service.objects.count()}")
print(f"{'='*50}")
print("\n¡Datos de demostración creados exitosamente!")
print("Ahora puedes visitar /armar-paquete/ para ver el constructor funcionando")
