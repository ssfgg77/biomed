#!/usr/bin/python
import sys
import logging
logging.basicConfig(stream=sys.stderr)
sys.path.insert(0,"/var/www/biomedai/")

from biomedai import app as application
application.secret_key = 'FGG55ttk$'
