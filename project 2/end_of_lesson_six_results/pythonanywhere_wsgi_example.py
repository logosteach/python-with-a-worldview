# /var/www/yourusername_pythonanywhere_com_wsgi.py
# This file contains the WSGI configuration required to serve up your
# web application at https://yourusername.pythonanywhere.com/
# It works by setting the variable 'application' to a WSGI handler.
#
# NOTE: This file does NOT live inside your project. On PythonAnywhere you paste
# this text into the WSGI file that the Web tab links to (Lesson 6, Step 18).
# Replace every "yourusername" with your own PythonAnywhere username.
import os
import sys

# The folder that contains manage.py
path = '/home/yourusername/project_2'
if path not in sys.path:
    sys.path.insert(0, path)

# Load SECRET_KEY and DJANGO_DEBUG from our secret .env file (Step 13)
from dotenv import load_dotenv
load_dotenv(os.path.join(path, '.env'))

# Tell Django where settings.py is: the prayer_journal folder, settings.py file
os.environ['DJANGO_SETTINGS_MODULE'] = 'prayer_journal.settings'

# Serve Django via WSGI
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
