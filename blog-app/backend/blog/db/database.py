import os
import django
from django.db import connection

def init_db():
    django.setup()
    from django.core.management import call_command
    call_command('migrate', '--run-syncdb', verbosity=0)
