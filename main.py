import asyncio
from model.movie import Movie
from scraper.page_actions import get_movie_info
from utils.helpers import id_aleatorio
from config import settings
from process_progress.id_progress import ProgressManager
from model.MediaWithOrderID import MediaWithOrderID 

async def main():
    progress_manager = ProgressManager()
    encontrado = False
    i = 0
    while not encontrado:
        id_actual = progress_manager.get_current_id
        url = settings.BASE_URL + str(id_actual)

        print(f"intentos: {i+1}, con id: {id_actual}", end="\r")
        i += 1

        # Llamada directa (asíncrona)
        info_movie = await get_movie_info(url)

        if info_movie is None:
            print(f"\n⚠️ No se encontró información para la película con id: {id_actual}")

        # Manejo de redirección (un solo nivel)
        # Se implementa el patrón Result para manejar múltiples objetos de retorno, en este caso un objeto que contenga la información de doblaje si existe
        if isinstance(info_movie, MediaWithOrderID):
            print(f"\n⚠️ La película con id: {id_actual} no está en español.")
            id_relacionado = info_movie.order_id
            if id_relacionado:
                print(f"ℹ️ Intentando con id relacionado: {id_relacionado}...")
                info_movie = await get_movie_info(settings.BASE_URL + str(id_relacionado))
                if info_movie is None:
                    print(f"⚠️ No se encontró información para el id relacionado: {id_relacionado}")
            else:
                print("ℹ️ No se encontró información de doblaje.")

        if info_movie and isinstance(info_movie, Movie):
            print(f'\n✅ Pelicula: {info_movie.title}, categorias: {info_movie.categorys}, descripcion: {info_movie.description}, url: {info_movie.video_url}')
            encontrado = True
            input("Presiona Enter para continuar...")

        progress_manager.increment_progress()

    input("Presiona Enter para terminar...")

if __name__ == '__main__':
    asyncio.run(main())