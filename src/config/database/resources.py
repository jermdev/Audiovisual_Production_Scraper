import os
from dotenv import load_dotenv

load_dotenv()

def get_url_conexion():
    url = os.getenv('DATABASE_URL')
    if url is None:
        print("Error: DATABASE_URL no definida en el archivo .env")
    return url

def get_database_progress_name():
    name = os.getenv('DATABASE_PROGRESS_NAME')
    if name is None:
        print("Error: DATABASE_PROGRESS_NAME no definida en el archivo .env")
    return name

def get_database_movieApp_name():
    name = os.getenv('DATABASE_MOVIEAPP_NAME')
    if name is None:
        print("Error en : DATABASE_MOVIEAPP_NAME no definida en variables de entorno")
    return name