import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'las_gilces.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Check if user already exists
if User.objects.filter(username='gabriel').exists():
    print('Usuario "gabriel" ya existe.')
else:
    # Create superuser
    User.objects.create_superuser(
        username='gabriel',
        email='gabriel@lasgilces.com',
        password='Meliodas*95'
    )
    print('Superusuario "gabriel" creado exitosamente!')
    print('Username: gabriel')
    print('Password: Meliodas*95')
