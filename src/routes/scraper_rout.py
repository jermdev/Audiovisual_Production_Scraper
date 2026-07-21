from fastapi import APIRouter
import asyncio
import uuid
import threading
import sys
from src.service.scraper_service import scraper_service

router = APIRouter(prefix="/scraper", tags=["Scraper"])

scraper_running = False
scraper_tasks = {}


def liberar_flag():
    global scraper_running
    scraper_running = False


def run_scraper_en_thread(task_id: str):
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
        liberar_flag()
        loop.close()


@router.get("/analisis")
async def scraper_analisis():
    global scraper_running

    if scraper_running:
        return {"message": "Ya hay un scraper en ejecución. Espera a que termine."}

    scraper_running = True
    task_id = str(uuid.uuid4())
    scraper_tasks[task_id] = {"status": "running"}

    thread = threading.Thread(
        target=run_scraper_en_thread,
        args=(task_id,),
        daemon=True
    )
    thread.start()

    return {
        "task_id": task_id,
        "message": "Scraper iniciado en segundo plano"
    }


@router.get("/status/{task_id}")
async def get_status(task_id: str):
    if task_id not in scraper_tasks:
        return {"error": "Task not found"}
    return scraper_tasks[task_id]