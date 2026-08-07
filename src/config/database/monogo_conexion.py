import os
from pymongo import MongoClient
from src.config.database.resources import get_url_conexion, get_database_name

# Variable global para el cliente (opcional, pero útil para reutilizar)
_client = None
_db = None

def get_client():
    global _client
    if _client is None:
        url = get_url_conexion()
        if url is None:
            raise ValueError("No se pudo obtener la URL de conexión")
        _client = MongoClient(url)
    return _client

def get_database():
    global _db
    if _db is None:
        client = get_client()
        db_name = get_database_name()
        if db_name is None:
            raise ValueError("No se pudo obtener el nombre de la base de datos")
        _db = client[db_name]
    return _db

def get_progress_collection():
    db = get_database()
    # Nombre de la colección: puedes ponerlo fijo o tomarlo de .env
    collection_name = os.getenv('PROGRESS_COLLECTION', 'progreso')
    return db[collection_name]

def get_movies_collection():
    db = get_database()
    collection_name = os.getenv('MOVIE_COLLECTION', 'movies')
    return db[collection_name]
