"""
Development settings for SmartDoc Request System.
Uses SQLite database and DEBUG mode enabled.
"""

from .base import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Database - SQLite for development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# CORS Settings - Allow frontend during development
CORS_ALLOWED_ORIGINS = [
    'http://localhost:5173',  # Vite default port
    'http://127.0.0.1:5173',
]

CORS_ALLOW_CREDENTIALS = True

# Security settings (relaxed for development)
CSRF_TRUSTED_ORIGINS = [
    'http://localhost:5173',
    'http://127.0.0.1:5173',
]

# Email backend - Console for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Print emails to console during development
print("🔧 Running in DEVELOPMENT mode")
print(f"📂 Database: SQLite at {DATABASES['default']['NAME']}")
print(f"🌐 Allowed origins: {CORS_ALLOWED_ORIGINS}")