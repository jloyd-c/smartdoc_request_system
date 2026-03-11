"""
Settings package initialization.
Automatically loads the correct settings based on DJANGO_SETTINGS_MODULE.
"""

import os

# Default to development settings
ENVIRONMENT = os.environ.get('DJANGO_ENV', 'development')

if ENVIRONMENT == 'production':
    from .production import *
else:
    from .development import *