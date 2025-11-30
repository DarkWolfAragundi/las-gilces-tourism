import os
import django
from django.core.files import File
from django.conf import settings

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'las_gilces.settings')
django.setup()

from tourism.models import Category, Service

def add_gastronomy_dishes():
    # 1. Get or Create Category
    category, created = Category.objects.get_or_create(
        name="Gastronomía",
        defaults={
            "description": "Delicias culinarias de la costa ecuatoriana, con el sabor único de Manabí.",
            "icon": "fa-utensils"
        }
    )
    print(f"Category '{category.name}' {'created' if created else 'retrieved'}.")

    # 2. Define Dishes
    dishes = [
        {
            "name": "Viche de Pescado",
            "description": "La sopa insignia de Manabí. Un caldo espeso y nutritivo a base de maní, que combina pescado fresco con una variedad de vegetales como yuca, plátano, choclo, camote y habas. Una explosión de sabor ancestral.",
            "price": 8.00,
            "image_filename": "viche_pescado.png"
        },
        {
            "name": "Ceviche de Camarón",
            "description": "El clásico ceviche ecuatoriano. Camarones frescos cocidos en su punto, servidos en una salsa de tomate cítrica con cebolla colorada, cilantro y limón. Acompañado infaltablemente de chifles y canguil o tostado.",
            "price": 10.00,
            "image_filename": "ceviche_camaron.png"
        },
        {
            "name": "Ceviche Mixto",
            "description": "Para los indecisos, lo mejor del mar en un solo plato. Una combinación perfecta de camarón, pescado curtido y calamar, marinados en limón y especias. Frescura garantizada.",
            "price": 12.00,
            "image_filename": "ceviche_mixto.png"
        },
        {
            "name": "Camarones Apanados",
            "description": "Camarones grandes y jugosos, empanizados y fritos hasta obtener un dorado perfecto y crujiente. Se sirven con arroz, patacones y una ensalada fresca.",
            "price": 11.00,
            "image_filename": "camarones_apanados.png"
        },
        {
            "name": "Pescado Frito",
            "description": "La pesca del día, frita entera para conservar todo su sabor. Piel crujiente y carne tierna, acompañada de patacones recién hechos y ensalada criolla.",
            "price": 9.00,
            "image_filename": "pescado_frito.png"
        },
        {
            "name": "Arroz Marinero",
            "description": "Un festín de mariscos mezclados con arroz sazonado. Incluye camarones, conchas, calamares y mejillones, todo cocinado con el sabor inconfundible del refrito costeño.",
            "price": 14.00,
            "image_filename": "arroz_marinero.png"
        },
        {
            "name": "Cazuela de Mariscos",
            "description": "Un plato reconfortante cocinado al horno en cazuela de barro. Una masa suave de plátano verde y maní, rellena de mariscos variados y pescado, burbujeante y deliciosa.",
            "price": 12.00,
            "image_filename": "cazuela_mariscos.png"
        },
        {
            "name": "Corviche",
            "description": "El bocadillo manabita por excelencia. Una masa ovalada de plátano verde rellena de pescado y maní, frita hasta quedar crocante por fuera y suave por dentro. Ideal con un toque de ají.",
            "price": 2.50,
            "image_filename": "corviche.png"
        }
    ]

    # 3. Create Services
    # Source directory for generated images (artifacts)
    # Note: In this environment, we need to copy from the artifacts dir to the media dir
    # But for this script, we'll assume the images are already moved to a temp location or we handle the copy manually before running this,
    # OR we can just point to the artifacts directory if we know it.
    # Since I can't easily know the absolute path of the artifacts dir dynamically in the script without passing it,
    # I will assume the images are in 'd:/PROYECTOS/PAGINAS WEB/PAGINA WEB TURISMO/las-gilces-tourism/temp_images/'
    # I will ensure to move them there first.
    
    temp_img_dir = os.path.join(settings.BASE_DIR, 'temp_images')
    if not os.path.exists(temp_img_dir):
        os.makedirs(temp_img_dir)

    for dish_data in dishes:
        service, created = Service.objects.get_or_create(
            name=dish_data["name"],
            defaults={
                "category": category,
                "description": dish_data["description"],
                "short_description": dish_data["description"][:250],
                "price": dish_data["price"],
                "duration": "N/A",
                "capacity": 100,
                "is_active": True,
                "featured": True # Make them featured so they show up easily
            }
        )
        
        if created:
            print(f"Service '{service.name}' created.")
            
            # Handle Image
            img_filename = dish_data["image_filename"]
            img_path = os.path.join(temp_img_dir, img_filename)
            
            if os.path.exists(img_path):
                with open(img_path, 'rb') as f:
                    service.image.save(img_filename, File(f), save=True)
                print(f"  Image '{img_filename}' attached.")
            else:
                print(f"  WARNING: Image '{img_filename}' not found at {img_path}.")
        else:
            print(f"Service '{service.name}' already exists.")

if __name__ == "__main__":
    add_gastronomy_dishes()
