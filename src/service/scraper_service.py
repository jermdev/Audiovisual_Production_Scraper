from src.scraper.page_actions import get_movie_info
from src.model.MediaWithOrderID import MediaWithOrderID


async def scraper_service(url :str, resouce_id: str ,TypeShow:str = "movie"):

    show_respost = None
    if (TypeShow == "movie" ):
        show_respost = await scraper_Movie(url, resouce_id)
    elif (TypeShow == "serie"):
        show_respost = await scraper_serie()
    return show_respost

async def scraper_Movie(url :str, resouce_id: str):
    link_Scrapeo = url+resouce_id

    info_movie = await get_movie_info(link_Scrapeo)
    if info_movie is None:
        print(f"\n⚠️ No se encontró información para la película con id: {resouce_id}")
    # Manejo de redirección (un solo nivel)
    if isinstance(info_movie, MediaWithOrderID):

        id_relacionado = info_movie.order_id
        if id_relacionado:
            print(f"ℹ️ Intentando con id relacionado: {id_relacionado}...")
            info_movie = await get_movie_info(url+id_relacionado)
            if info_movie is None:
                print(f"⚠️ No se encontró información para el id relacionado: {id_relacionado}")
        else:
            print("ℹ️ No se encontró información de doblaje.")

    return info_movie 

async def scraper_serie() :
    print("Falta implementar")
    return None