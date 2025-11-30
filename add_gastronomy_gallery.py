import os
import django
from django.core.files import File
from django.conf import settings

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'las_gilces.settings')
django.setup()

from tourism.models import GalleryItem

def add_gastronomy_to_gallery():
    # Define gallery items for gastronomy
    gallery_items = [
        {
            "title": "Viche de Pescado",
            "description": "Sopa tradicional manabita con pescado fresco y maní",
            "image_filename": "viche_pescado.png"
        },
        {
            "title": "Ceviche de Camarón",
            "description": "Camarones frescos en salsa de tomate cítrica",
            "image_filename": "ceviche_camaron.png"
        },
        {
            "title": "Ceviche Mixto",
            "description": "Lo mejor del mar en un solo plato",
            "image_filename": "ceviche_mixto.png"
        }
    ]

    temp_img_dir = os.path.join(settings.BASE_DIR, 'temp_images')

    for item_data in gallery_items:
        gallery_item, created = GalleryItem.objects.get_or_create(
            title=item_data["title"],
            defaults={
                "description": item_data["description"],
                "item_type": "photo",
                "category": "gastronomy",
                "is_active": True,
                "order": 0
            }
        )
        
        if created:
            print(f"Gallery item '{gallery_item.title}' created.")
            
            # Handle Image
            img_filename = item_data["image_filename"]
            img_path = os.path.join(temp_img_dir, img_filename)
            
            if os.path.exists(img_path):
                with open(img_path, 'rb') as f:
                    gallery_item.image.save(img_filename, File(f), save=True)
                print(f"  Image '{img_filename}' attached.")
            else:
                print(f"  WARNING: Image '{img_filename}' not found at {img_path}.")
        else:
            print(f"Gallery item '{gallery_item.title}' already exists.")

if __name__ == "__main__":
    add_gastronomy_to_gallery()
