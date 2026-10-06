from src.service.scraper_service import scraper_service
from src.config import settings
from src.client.DinoMovieClient import DinoMovieClient
from src.config.DinoMovie_settings import DINOMOVIE_API_KEY
from src.repository.movies_to_update.Update_Movies_Repository import UpdateMoviesrepository
from src.service.MessengerTelegram import MessengerTelegram
from src.config.telegram_settings import BOT_TOKEN, CHAT_ID
from src.service.NotificacionService import NotificacionService

async def DataToUpdateMovieMediaUrl(url: str, id: str):
    showResponse = await scraper_service(url=url, resouce_id=id)

    if showResponse is None:
        print("No se obtuvo el Show - IN (AnalisisPage)")
        return None

    return {
        "MediaURl": showResponse.get_stream_url()
    }

async def UpdateMoviesUrl():
    url = settings.BASE_URL
    updateMoviesrepository = UpdateMoviesrepository()
    listOfMoviesToUpdate = await updateMoviesrepository.getMoviesToUdpate()

    telegramMessager = MessengerTelegram(BOT_TOKEN, CHAT_ID)
    notificacionService = NotificacionService(telegramMessager)
    dinoClient = DinoMovieClient(DINOMOVIE_API_KEY)

    actualizados: list = []
    sinActualizar: list = []

    print(f"Total de películas a procesar: {len(listOfMoviesToUpdate) if listOfMoviesToUpdate else 0}")

    try:
        for contentToUpdate in listOfMoviesToUpdate or []:
            resourceId = str(contentToUpdate.get("_id"))
            originalIdFromSource = contentToUpdate.get("originalAlphIdFromOriginalSource")

            if not originalIdFromSource:
                print(f"⚠️ Película ID {resourceId} no cuenta con 'originalAlphIdFromOriginalSource'.")
                sinActualizar.append(contentToUpdate)
                continue

            try:
                urlUpdated = await DataToUpdateMovieMediaUrl(url, originalIdFromSource)

                if urlUpdated is None:
                    sinActualizar.append(contentToUpdate)
                    continue

                responseOfUpdate = await dinoClient.updateMovieMediaUrl(id=resourceId, newUrlMedia=urlUpdated["MediaURl"])

                if responseOfUpdate is not None:
                    actualizados.append(contentToUpdate)
                else:
                    actualizados.append(contentToUpdate)
            except Exception as e:
                print(f"❌ Error procesando película {resourceId} ({originalIdFromSource}): {e}")
                sinActualizar.append(contentToUpdate)
    finally:
        await dinoClient.close()
        mensaje_telegram = f"Películas actualizadas: {len(actualizados)}\nSin actualizar: {len(sinActualizar)}"
        try:
            await notificacionService.sendMessage(mensaje_telegram)
        except Exception as e:
            print(f"⚠️ No se pudo enviar notificación de Telegram: {e}")
