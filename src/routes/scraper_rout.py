from fastapi import APIRouter
import uuid
import threading
from src.tasks.run_scraper_en_thread import run_scraper_en_thread


router = APIRouter(prefix="/scraper", tags=["Scraper"])

scraper_running = {"activo": False}
scraper_tasks = {}



@router.get("/analisis")
async def scraper_analisis():
    global scraper_running

    if scraper_running["activo"]:
        return {"message": "Ya hay un scraper en ejecución. Espera a que termine."}

    scraper_running["activo"] = True
    task_id = str(uuid.uuid4())
    scraper_tasks[task_id] = {"status": "running"}

    thread = threading.Thread(
        target=run_scraper_en_thread,
        args=(scraper_tasks, scraper_running, task_id),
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