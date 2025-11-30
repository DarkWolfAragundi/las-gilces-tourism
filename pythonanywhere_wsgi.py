"""
WSGI config for PythonAnywhere deployment.

This file is used by PythonAnywhere to serve your Django application.
You'll need to update the paths below to match your PythonAnywhere username.
"""

import os
import sys

# Add your project directory to the sys.path
# IMPORTANT: Replace 'YOUR_USERNAME' with your actual PythonAnywhere username
path = '/home/YOUR_USERNAME/las-gilces-tourism'
if path not in sys.path:
    sys.path.insert(0, path)

# Set environment variable to tell Django where settings are
os.environ['DJANGO_SETTINGS_MODULE'] = 'las_gilces.settings'

# Activate your virtual environment
# IMPORTANT: Replace 'YOUR_USERNAME' with your actual PythonAnywhere username
activate_this = '/home/YOUR_USERNAME/.virtualenvs/las-gilces-env/bin/activate_this.py'
with open(activate_this) as f:
    exec(f.read(), {'__file__': activate_this})

# Import Django's WSGI handler
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
