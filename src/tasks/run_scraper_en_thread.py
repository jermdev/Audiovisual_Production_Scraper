import sys
from src.service.scraper_service import scraper_service
import asyncio

def liberar_flag():
    
    return False

def run_scraper_en_thread(scraper_tasks:dict, scraper_running: dict, task_id: str):
    """
    Corre scraper_service() en un hilo separado, con su propio
    event loop Proactor (necesario en Windows para que Playwright
    pueda lanzar el subproceso del navegador).
    """
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    try:
        loop.run_until_complete(scraper_service())
        scraper_tasks[task_id]["status"] = "completed"
    except Exception as e:
        scraper_tasks[task_id]["status"] = "error"
        scraper_tasks[task_id]["error"] = str(e)
    finally:
        scraper_running["activo"] = liberar_flag()
        loop.close()