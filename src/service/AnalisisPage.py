
from src.service.scraper_service import scraper_service
from src.config import settings
from repository.process_progress.id_progress import ProgressManager

async def analisisPage( TypeShow:str = "Movie"):
    progress_manager = ProgressManager()
    id_actual = str(progress_manager.get_current_id)
    url = settings.BASE_URL

    showResponse = await scraper_service(url, id_actual, TypeShow)

    respons = None

    if (showResponse == None ):
        print("No se obtuvo el Show - IN (AnalisisPage)")
    else :
        respons = showResponse
    
    progress_manager.increment_progress()

    return respons
