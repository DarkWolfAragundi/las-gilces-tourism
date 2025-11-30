# Script para actualizar las categorías de servicios
# Ejecutar desde el shell de Django: python manage.py shell < update_categories.py

from tourism.models import Category, Service

print("=== Actualización de Categorías de Servicios ===\n")

# 1. Obtener o crear las nuevas categorías
print("1. Creando nuevas categorías...")

tours_actividades, created = Category.objects.get_or_create(
    slug='tours-y-actividades',
    defaults={
        'name': 'Tours y Actividades',
        'description': 'Experiencias turísticas, excursiones, aventuras y actividades recreativas',
        'icon': 'fa-hiking'
    }
)
if created:
    print("   ✓ Creada: Tours y Actividades")
else:
    print("   - Ya existe: Tours y Actividades")

alojamiento, created = Category.objects.get_or_create(
    slug='alojamiento',
    defaults={
        'name': 'Alojamiento',
        'description': 'Opciones de hospedaje y estadía',
        'icon': 'fa-bed'
    }
)
if created:
    print("   ✓ Creada: Alojamiento")
else:
    print("   - Ya existe: Alojamiento")

gastronomia, created = Category.objects.get_or_create(
    slug='gastronomia',
    defaults={
        'name': 'Gastronomía',
        'description': 'Experiencias culinarias y comida típica',
        'icon': 'fa-utensils'
    }
)
if created:
    print("   ✓ Creada: Gastronomía")
else:
    print("   - Ya existe: Gastronomía")

# 2. Migrar servicios de categorías antiguas a la nueva categoría unificada
print("\n2. Migrando servicios...")

old_category_slugs = [
    'tours-y-excursiones',
    'turismo-de-aventura-suave',
    'turismo-de-naturaleza',
    'actividades'
]

total_migrated = 0
for slug in old_category_slugs:
    try:
        old_category = Category.objects.get(slug=slug)
        count = old_category.services.all().count()
        
        #  Mover servicios a la nueva categoría
        old_category.services.all().update(category=tours_actividades)
        
        print(f"   ✓ Migrados {count} servicios de '{old_category.name}'")
        total_migrated += count
        
    except Category.DoesNotExist:
        print(f"   - No se encontró categoría con slug '{slug}'")

print(f"\n   Total de servicios migrados: {total_migrated}")

# 3. Eliminar categorías antiguas
print("\n3. Eliminando categorías antiguas...")

for slug in old_category_slugs:
    try:
        old_category = Category.objects.get(slug=slug)
        category_name = old_category.name
        old_category.delete()
        print(f"   ✓ Eliminada: {category_name}")
    except Category.DoesNotExist:
        pass

# 4. Mostrar resumen final
print("\n=== Resumen Final ===")
print(f"Categorías activas:")
for cat in Category.objects.all().order_by('name'):
    service_count = cat.services.count()
    print(f"   • {cat.name}: {service_count} servicios")

print("\n✅ Actualización completada!")
