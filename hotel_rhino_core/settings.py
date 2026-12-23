import os
from pathlib import Path
from dotenv import load_dotenv
import dj_database_url

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env (do not override platform env vars)
load_dotenv(BASE_DIR / '.env', override=False)

SECRET_KEY = os.getenv('SECRET_KEY', 'default-django-insecure-secret-key-hotel-rhino')
DEBUG = os.getenv('DEBUG', 'True') == 'True'

ALLOWED_HOSTS = [host.strip() for host in os.getenv('ALLOWED_HOSTS', 'localhost,127.0.0.1,.vercel.app,hotelraino.com.np,.hotelraino.com.np').split(',') if host.strip()]

# Application definition
INSTALLED_APPS = [
    # Django Unfold must be placed before django.contrib.admin
    'unfold',
    'unfold.contrib.forms',
    'unfold.contrib.inlines',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.humanize',
    # App
    'thakali_app',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'hotel_rhino_core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'thakali_app.context_processors.restaurant_settings',
            ],
        },
    },
]

WSGI_APPLICATION = 'hotel_rhino_core.wsgi.application'

# Database configuration: auto-detect PostgreSQL via DATABASE_URL; fallback to SQLite (/tmp on Vercel, local file otherwise)
DATABASE_URL = os.getenv('DATABASE_URL')
USE_SQLITE_LOCAL = os.getenv('USE_SQLITE_LOCAL', 'False') == 'True'
if DATABASE_URL and not USE_SQLITE_LOCAL:
    # Auto-switch Supabase Session pooler (5432, max 15) to Transaction pooler (6543) on Vercel
    if os.getenv('VERCEL') and 'pooler.supabase.com:5432' in DATABASE_URL:
        DATABASE_URL = DATABASE_URL.replace('pooler.supabase.com:5432', 'pooler.supabase.com:6543')
    DATABASES = {
        'default': dj_database_url.config(
            default=DATABASE_URL,
            conn_max_age=0,
            conn_health_checks=False,
        )
    }
    DATABASES['default']['DISABLE_SERVER_SIDE_CURSORS'] = True
else:
    sqlite_path = Path('/tmp/db.sqlite3') if os.getenv('VERCEL') else BASE_DIR / 'db.sqlite3'
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': sqlite_path,
        }
    }

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization - Nepal Standard Time (UTC+05:45)
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kathmandu'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
WHITENOISE_USE_FINDERS = True

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = '/staff/login/'
LOGIN_REDIRECT_URL = '/dashboard/'
LOGOUT_REDIRECT_URL = '/staff/login/'

# Secret Admin Vault Route
SECRET_ADMIN_VAULT_URL = os.getenv('SECRET_ADMIN_VAULT_URL', 'rhino-vault-9x7k/').strip('/') + '/'

# Security headers
X_FRAME_OPTIONS = os.getenv('X_FRAME_OPTIONS', 'DENY')
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True

# VAPID & Notification keys
VAPID_PUBLIC_KEY = os.getenv('VAPID_PUBLIC_KEY', '')
VAPID_PRIVATE_KEY = os.getenv('VAPID_PRIVATE_KEY', '')
VAPID_CLAIMS_EMAIL = os.getenv('VAPID_CLAIMS_EMAIL', 'mailto:admin@hotelrhinothakali.com')

# Unfold theme configurations
UNFOLD = {
    "SITE_TITLE": "Hotel Raino - Thakali RMS",
    "SITE_HEADER": "Hotel Raino Dashboard",
    "SITE_SUBHEADER": "Authentic Himalayan Thakali RMS & Kitchen",
    "THEME": "light",
    "COLORS": {
        "primary": {
            "50": "248 244 234",
            "100": "233 217 188",
            "200": "216 189 150",
            "300": "182 106 54",
            "400": "182 106 54",
            "500": "182 106 54",
            "600": "59 36 24",
            "700": "36 22 15",
            "800": "36 22 15",
            "900": "24 14 10",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
    },
}
