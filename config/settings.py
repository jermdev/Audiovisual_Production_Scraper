import os
from dotenv import load_dotenv
from pathlib import Path
# Cargar variables de entorno desde el archivo .env
load_dotenv()

def str_to_bool(value):
    return str(value).lower() in ('true', '1', 't', 'yes', 'y', 'on')

BASE_URL = os.getenv('BASE_URL')
WAIT_UNTIL = os.getenv('WAIT_UNTIL')
HEADLESS = str_to_bool(os.getenv('HEADLESS'))
DEVICE_NAME = os.getenv('DEVICE_NAME')
BROWSER_ARGS = os.getenv('BROWSER_ARGS').split(',') if os.getenv('BROWSER_ARGS') else [
    '--disable-gpu',
    '--disable-dev-shm-usage',
    '--no-sandbox',
    '--disable-setuid-sandbox'
]
