"""
WSGI config for hmsproject project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hmsproject.settings')

application = get_wsgi_application()
