import os
from dotenv import load_dotenv

load_dotenv()

def get_url_conexion():
    url = os.getenv('DATABASE_URL')
    if url is None:
        print("Error: DATABASE_URL no definida en el archivo .env")
    return url

def get_database_name():
    name = os.getenv('DATABASE_NAME')
    if name is None:
        print("Error: DATABASE_NAME no definida en el archivo .env")
    return name