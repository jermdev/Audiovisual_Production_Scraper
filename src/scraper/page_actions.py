import gc
from src.scraper.browser import create_browser_and_page
from src.scraper.interceptors import extract_spanish_content, extract_next_data_from_page  # Importamos las nuevas
from src.model.movie import Movie
from src.model.MediaWithOrderID import MediaWithOrderID


async def get_movie_info(page_url, timeout=10):
    playwright, browser, context, page = await create_browser_and_page()
    movie = None
    
    found_media_with_order_id = None

    try:
        # Navegamos y esperamos que la página cargue completamente
        await page.goto(page_url, wait_until='networkidle', timeout=timeout * 1000)

        # Extraemos el script __NEXT_DATA__
        next_data = await extract_next_data_from_page(page)
        if not next_data:
            print("⚠️ No se pudo obtener __NEXT_DATA__")
            return None

        #Obtener subtitulos

        # Obtenemos pageProps del JSON
        page_props = next_data.get('props', {}).get('pageProps', {})
        if not page_props:
            print("⚠️ No se encontró pageProps en __NEXT_DATA__")
            return None

        # Extraemos el contenido en español de pageProps
        # Esperamos dos objetos de retorno: uno que indique si la película está en español y otro con la información de la película o del doblaje en español
        respost_data = extract_spanish_content(page_props)
        
        if not respost_data or not respost_data.get("movie_id_isSpanish", False):

            print("⚠️ La página no está en español (subtitleLang no es 'es') o no se pudieron extraer los datos.")
            found_media_with_order_id = MediaWithOrderID(order_id=respost_data.get("movie_info", {}).get("id"), media=respost_data.get("movie_info"))

            return found_media_with_order_id

        movie_data = respost_data.get("movie_info")
        if not movie_data:
            print("⚠️ No se encontró información de la película en pageProps")
            return None
        
        movie = Movie(
            original_id=movie_data.get('id'),
            alfaNumeric_id=movie_data.get('paramIds'),
            title=movie_data.get('name'),
            description=movie_data.get('introduction'),
            poster_horizontal_url=movie_data.get('coverHorizontalUrl'),
            poster_vertical_url=movie_data.get('coverVerticalUrl'),
            video_url=movie_data.get('videoUrl'),
            subtitules_url=movie_data.get('spanishSubtitle'),  # Puede ser un dict o None
            categorys=movie_data.get('tagNameList', []),
        )
        print("✅ Movie creado correctamente con todos los datos.")
        return movie

    except Exception as e:
        print(f"❌ Error durante la navegación o extracción: {e}")
        return None
    finally:
        if page:
            await page.close()
        if context:
            await context.close()
        if browser:
            await browser.close()
        if playwright:
            await playwright.stop()
        gc.collect()


def get_series_info():
    print("Implementar en un futuro")