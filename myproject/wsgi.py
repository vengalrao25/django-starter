"""
WSGI config for myproject. Used when you deploy to a production server.
You can ignore this while learning the basics.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")

application = get_wsgi_application()
