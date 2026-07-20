# scraper/interceptors.py
import json
from typing import Optional, Dict, Any

# ======================================================
# Función para extraer el script __NEXT_DATA__ del DOM
# ======================================================


async def extract_next_data_from_page(page) -> Optional[Dict[str, Any]]:
    """
    Extrae el contenido del script __NEXT_DATA__ de la página.
    """
    try:
        script_content = await page.evaluate('''
            () => {
                const script = document.getElementById('__NEXT_DATA__');
                return script ? script.textContent : null;
            }
        ''')
        if not script_content:
            print("⚠️ No se encontró el script __NEXT_DATA__ en la página.")
            return None
        data = json.loads(script_content)
        return data
    except Exception as e:
        print(f"❌ Error al extraer __NEXT_DATA__: {e}")
        return None


# ======================================================
# Función para extraer datos de pageProps (solo español)
# ======================================================

def extract_spanish_content(page_props: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Extrae todos los datos de pageProps si el idioma de subtítulos es español.
    Retorna un diccionario con todos los campos, o None si no es español.
    """

    dubbing_list_found = page_props.get('dubbingList', [])
    dubbing_spanish = None
    if dubbing_list_found:
        spanish_dub = next(
            (dub for dub in dubbing_list_found if dub.get('dubLang') == 'es'),
            None
        )
        if spanish_dub:
            dubbing_spanish = spanish_dub
            print("✅ Doblaje en español encontrado.")
        else:
            print("ℹ️ No hay doblaje en español en dubbingList.")

    if page_props.get('subtitleLang') != "es":
        print(f"❌ subtitleLang no es 'es' (es: {page_props.get('subtitleLang')}). Descartando.")
        # Implemetar el patron Result manejar multiples objetos de retorno, en este caso un objeto que contenga la información de doblaje si existe
        return {"movie_id_isSpanish": False, "movie_info": dubbing_spanish, }

        

    # ===========================
    # 1. DATOS GENERALES
    # ===========================
    result = {
        "id": page_props.get('id'),
        "paramIds": page_props.get('paramIds'),
        "name": page_props.get('name'),
        "introduction": page_props.get('introduction'),
        "coverVerticalUrl": page_props.get('coverVerticalUrl'),
        "coverHorizontalUrl": page_props.get('coverHorizontalUrl'),
        "tagNameList": page_props.get('tagNameList', []),
        "videoUrl": None,
        "selectedQuality": None,
        "spanishSubtitle": None,
        "dubbingInfo": None,  # Información del doblaje (si existe)
        "mediaInfoList": page_props.get('mediaInfoList', []),
        "episodeVo": page_props.get('episodeVo', []),
        "dubbingList": dubbing_list_found,
    }

    # ===========================
    # 2. MEJOR ENLACE DE VIDEO (Prioridad: SD > LD > FD)
    # ===========================
    media_list = page_props.get('mediaInfoList', [])
    quality_priority = {
        "GROOT_SD": 3,
        "GROOT_LD": 2,
        "GROOT_FD": 1
    }

    best_video = None
    best_priority = -1

    for media in media_list:
        definition = media.get('currentDefinition')
        priority = quality_priority.get(definition, 0)
        if priority > best_priority:
            best_priority = priority
            best_video = media

    if best_video:
        result["videoUrl"] = best_video.get('mediaUrl')
        result["selectedQuality"] = best_video.get('currentDefinition')
        print(f"✅ Video encontrado: {result['selectedQuality']}")
    else:
        print("⚠️ No se encontraron enlaces de video en mediaInfoList")

    # ===========================
    # 3. SUBTÍTULOS EN ESPAÑOL
    # ===========================
    episode_list = page_props.get('episodeVo', [])
    if episode_list:
        subtitles = episode_list[0].get('subtitlingList', [])
        spanish_sub = next(
            (sub for sub in subtitles if sub.get('language') == 'es' or sub.get('lang') == 'es'),
            None
        )
        if spanish_sub:
            result["spanishSubtitle"] = spanish_sub
            print("✅ Subtítulos en español encontrados.")
        else:
            print("ℹ️ No hay subtítulos en español en subtitlingList.")
    else:
        print("ℹ️ No hay episodios en episodeVo.")

    # PLanteando el pantron Result para manejar multiples objetos de retorno, en este caso un objeto que contenga la información de doblaje si existe
    return { "movie_id_isSpanish": True, "movie_info":result}

def search_in_dubbingList(dubbing_list, language='es'):
    """
    Busca un doblaje en la lista de doblajes por idioma.
    Retorna el doblaje si se encuentra, o None si no.
    """
    if not dubbing_list:
        print("ℹ️ La lista de doblajes está vacía.")
        return None

    for dub in dubbing_list:
        if dub.get('dubLang') == language:
            print(f"✅ Doblaje encontrado para idioma: {language}")
            return dub

    print(f"ℹ️ No se encontró doblaje para idioma: {language}")
    return None