from django.core.management.base import BaseCommand
from tourism.models import Category, Service


class Command(BaseCommand):
    help = 'Consolida las categorías de servicios en 3 principales'

    def handle(self, *args, **options):
        self.stdout.write("=== Actualización de Categorías ===\n")
        
        # 1. Crear/actualizar las nuevas categorías
        self.stdout.write("1. Configurando categorías principales...")
        
        tours, _ = Category.objects.update_or_create(
            slug='tours-y-actividades',
            defaults={
                'name': 'Tours y Actividades',
                'description': 'Experiencias turísticas, excursiones, aventuras y actividades recreativas',
                'icon': 'fa-hiking'
            }
        )
        self.stdout.write(self.style.SUCCESS(f'   ✓ {tours.name}'))
        
        alojamiento, _ = Category.objects.update_or_create(
            slug='alojamiento',
            defaults={
                'name': 'Alojamiento',
                'description': 'Opciones de hospedaje y estadía',
                'icon': 'fa-bed'
            }
        )
        self.stdout.write(self.style.SUCCESS(f'   ✓ {alojamiento.name}'))
        
        gastronomia, _ = Category.objects.update_or_create(
            slug='gastronomia',
            defaults={
                'name': 'Gastronomía',
                'description': 'Experiencias culinarias y comida típica',
                'icon': 'fa-utensils'
            }
        )
        self.stdout.write(self.style.SUCCESS(f'   ✓ {gastronomia.name}'))
        
        # 2. Migrar servicios de categorías antiguas
        self.stdout.write("\n2. Migrando servicios...")
        
        old_slugs = [
            'tours-y-excursiones',
            'turismo-de-aventura-suave', 
            'turismo-de-naturaleza',
            'actividades'
        ]
        
        total = 0
        for slug in old_slugs:
            try:
                old_cat = Category.objects.get(slug=slug)
                count = old_cat.services.count()
                old_cat.services.all().update(category=tours)
                self.stdout.write(f'   Migrados {count} servicios de "{old_cat.name}"')
                total += count
            except Category.DoesNotExist:
                pass
        
        self.stdout.write(self.style.SUCCESS(f'   Total migrados: {total}'))
        
        # 3. Eliminar categorías antiguas
        self.stdout.write("\n3. Limpiando categorías antiguas...")
        deleted = Category.objects.filter(slug__in=old_slugs).delete()
        self.stdout.write(self.style.SUCCESS(f'   Eliminadas: {deleted[0]} categorías'))
        
        # 4. Resumen
        self.stdout.write("\n=== Resumen Final ===")
        for cat in Category.objects.all().order_by('name'):
            count = cat.services.count()
            self.stdout.write(f'   • {cat.name}: {count} servicios')
        
        self.stdout.write(self.style.SUCCESS('\n✅ Actualización completada!'))
