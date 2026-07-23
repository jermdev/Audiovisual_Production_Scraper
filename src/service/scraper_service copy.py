import time
from src.model.movie import Movie
from src.scraper.page_actions import get_movie_info
from src.config import settings
from src.process_progress.id_progress import ProgressManager
from src.model.MediaWithOrderID import MediaWithOrderID


async def scraper_service(max_duration_seconds: float | None = None, TypeShow:str = "Movie"):
    progress_manager = ProgressManager()
    start_time = time.monotonic()
    intentos = 0
    encontrados: list[Movie] = []

    def tiempo_agotado() -> bool:
        if max_duration_seconds is None:
            return False
        return (time.monotonic() - start_time) >= max_duration_seconds

    while not tiempo_agotado():
        id_actual = progress_manager.get_current_id
        url = settings.BASE_URL + str(id_actual)

        intentos += 1
        print(f"intentos: {intentos}, con id: {id_actual}", end="\r")

        # Llamada directa (asíncrona) — corre completa, sin interrupción.
        info_movie = await get_movie_info(url)

        if info_movie is None:
            print(f"\n⚠️ No se encontró información para la película con id: {id_actual}")

        # Manejo de redirección (un solo nivel)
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
            print(
                f'\n✅ Pelicula: {info_movie.title}, categorias: {info_movie.categorys}, '
                f'descripcion: {info_movie.description}, url: {info_movie.get_stream_url()}'
            )
            encontrados.append(info_movie)
            # Implementar el registro de ...

        progress_manager.increment_progress()

    print(
        f"\n⏱️ Ciclo terminado. Tiempo agotado: {tiempo_agotado()}. "
        f"Intentos: {intentos}. Encontrados: {len(encontrados)}."
    )

    return {
        "tiempo_agotado": tiempo_agotado(),
        "intentos": intentos,
        "total_encontrados": len(encontrados),
        "encontrados": [m.title for m in encontrados],
    }