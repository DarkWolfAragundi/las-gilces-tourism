from django.core.management.base import BaseCommand
from tourism.models import Category, Service


class Command(BaseCommand):
    help = 'Limpia categorías duplicadas y deja solo las 3 principales'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING("=== LIMPIEZA DE CATEGORÍAS ===\n"))
        
        # Mostrar estado actual
        self.stdout.write("Estado actual:")
        for cat in Category.objects.all():
            self.stdout.write(f"   • {cat.name} (slug: {cat.slug}) - {cat.services.count()} servicios")
        
        # Asegurar que existan las 3 categorías principales
        self.stdout.write("\n1. Asegurando categorías principales...")
        
        tours, _ = Category.objects.get_or_create(
            slug='tours-y-actividades',
            defaults={
                'name': 'Tours y Actividades',
                'description': 'Experiencias turísticas, excursiones, aventuras y actividades recreativas',
                'icon': 'fa-hiking'
            }
        )
        
        alojamiento, _ = Category.objects.get_or_create(
            slug='alojamiento',
            defaults={
                'name': 'Alojamiento',
                'description': 'Opciones de hospedaje y estadía',
                'icon': 'fa-bed'
            }
        )
        
        gastronomia, _ = Category.objects.get_or_create(
            slug='gastronomia',
            defaults={
                'name': 'Gastronomía',
                'description': 'Experiencias culinarias y comida típica',
                'icon': 'fa-utensils'
            }
        )
        
        # IDs de categorías a mantener
        keep_ids = [tours.id, alojamiento.id, gastronomia.id]
        self.stdout.write(self.style.SUCCESS(f"   Manteniendo: {tours.name}, {alojamiento.name}, {gastronomia.name}"))
        
        # Migrar todos los servicios de otras categorías a "Tours y Actividades"
        self.stdout.write("\n2. Migrando servicios...")
        other_categories = Category.objects.exclude(id__in=keep_ids)
        
        for cat in other_categories:
            count = cat.services.count()
            if count > 0:
                cat.services.all().update(category=tours)
                self.stdout.write(f"   Migrados {count} servicios de '{cat.name}' → {tours.name}")
        
        # Eliminar todas las categorías excepto las 3 principales
        self.stdout.write("\n3. Eliminando categorías antiguas...")
        deleted_count, details = Category.objects.exclude(id__in=keep_ids).delete()
        self.stdout.write(self.style.SUCCESS(f"   Eliminadas {deleted_count} categorías"))
        
        # Mostrar resultado final
        self.stdout.write("\n=== RESULTADO FINAL ===")
        for cat in Category.objects.all().order_by('name'):
            count = cat.services.count()
            self.stdout.write(self.style.SUCCESS(f"   ✓ {cat.name}: {count} servicios"))
        
        self.stdout.write(self.style.SUCCESS('\n✅ Limpieza completada!'))
