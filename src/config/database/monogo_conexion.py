import os
from pymongo import MongoClient
from src.config.database.resources import get_url_conexion, get_database_progress_name, get_database_movieApp_name

# Variable global para el cliente (opcional, pero útil para reutilizar)
_client = None


def get_client():
    global _client
    if _client is None:
        url = get_url_conexion()
        if url is None:
            raise ValueError("No se pudo obtener la URL de conexión")
        _client = MongoClient(url)
    return _client

def get_database_progress():
    
    client = get_client()
    db_name = get_database_progress_name()
    if db_name is None:
        raise ValueError("No se pudo obtener el nombre de la base de datos")
    return client[db_name]

def get_database_movieApp():
    
    _client = get_client()
    db_name = get_database_movieApp_name()
    if db_name is None:
        raise ValueError("No se pudo obener el nombre de la base de datos")
    return _client[db_name]

def get_progress_collection():
    db = get_database_progress()
    # Nombre de la colección: puedes ponerlo fijo o tomarlo de .env
    collection_name = os.getenv('PROGRESS_COLLECTION', 'progreso')
    return db[collection_name]

def get_moviesApp_collection():
    db = get_database_movieApp()
    collection_name = os.getenv('UPDATE_MOVIE_COLLECTION')
    return db[collection_name]

def close_mongo_client():
    global _client
    if _client is not None:
        _client.close()
        _client = None