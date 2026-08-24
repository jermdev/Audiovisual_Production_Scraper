import asyncio
from src.config.database.monogo_conexion import get_moviesApp_collection
class UpdateMoviesrepository :
    def __init__(self):
        self._collection = get_moviesApp_collection()

    async def getMoviesToUdpate(self):
        def operacion_sincrona():
            cursor = self._collection.find({})
            return list(cursor)
        array_movies_to_update = await asyncio.to_thread(operacion_sincrona)

        return array_movies_to_update