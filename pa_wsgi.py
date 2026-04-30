# ─────────────────────────────────────────────────────────────────────────────
# PythonAnywhere WSGI Configuration — Thoughts Corner
#
# HOW TO USE:
#   1. Go to PythonAnywhere → Web tab
#   2. Click the link next to "WSGI configuration file"
#      (looks like: /var/www/yourusername_pythonanywhere_com_wsgi.py)
#   3. DELETE everything in that file
#   4. Paste the code below — replace YOUR_USERNAME with your PA username
#   5. Click Save
# ─────────────────────────────────────────────────────────────────────────────

import os
import sys

# ── Point Python to your project ─────────────────────────────────────────────
# Replace YOUR_USERNAME with your actual PythonAnywhere username
path = '/home/YOUR_USERNAME/thoughts-corner'
if path not in sys.path:
    sys.path.insert(0, path)

# ── Tell Django which settings module to load ─────────────────────────────────
os.environ['DJANGO_SETTINGS_MODULE'] = 'core.settings'

# ── Hand off to Django ────────────────────────────────────────────────────────
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
