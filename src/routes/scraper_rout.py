from fastapi import APIRouter
import uuid
import threading
from src.tasks.run_scraper_en_thread import run_scraper_en_thread


router = APIRouter(prefix="/scraper", tags=["Scraper"])

scraper_running = {"activo": False}
scraper_tasks = {}

@router.post("/analisis")
@router.post("/analisis/{show_type}/{max_duration_seconds}")
async def scraper_analisis(max_duration_seconds: int = 60, show_type: str = "movie" ):
    """
    max_duration_seconds: tiempo máximo (en segundos) que se le permite
    correr al scraper en este ciclo. Default: 3600 (1 hora).
    CronJobs puede pasarlo como query param si quieres variarlo por hora
    programada, ej: /scraper/analisis?max_duration_seconds=1800
    """
    global scraper_running

    if scraper_running["activo"]:
        return {"message": "Ya hay un scraper en ejecución. Espera a que termine."}

    scraper_running["activo"] = True
    task_id = str(uuid.uuid4())
    scraper_tasks[task_id] = {"status": "running"}

    thread = threading.Thread(
        target=run_scraper_en_thread,
        args=(scraper_tasks, scraper_running, task_id, max_duration_seconds, show_type),
        daemon=True
    )
    thread.start()

    return {
        "task_id": task_id,
        "message": f"Scraper iniciado en segundo plano (máx {max_duration_seconds}s)"
    }


@router.get("/status/{task_id}")
async def get_status(task_id: str):
    if task_id not in scraper_tasks:
        return {"error": "Task not found"}
    return scraper_tasks[task_id]


@router.get("/keep-alive")
async def keep_alive():
    """
    Endpoint aparte, solo para que CronJobs mantenga vivo el hosting.
    No toca el flag scraper_running ni arranca nada del scraper.
    """
    return {"status": "ok"}