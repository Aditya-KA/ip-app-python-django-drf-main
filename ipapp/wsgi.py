# ──────────────────────────────────────────────
# WSGI config for ipapp project
# ──────────────────────────────────────────────
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ipapp.settings")
application = get_wsgi_application()
