"""
WSGI config for hotel_rhino_core project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_rhino_core.settings')

application = get_wsgi_application()

# Auto-run pending migrations on Vercel cold start so Supabase tables always exist
if os.getenv('VERCEL'):
    try:
        from django.core.management import call_command
        call_command('migrate', interactive=False)
    except Exception:
        pass

app = application
