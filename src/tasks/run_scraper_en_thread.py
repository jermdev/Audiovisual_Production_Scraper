import sys
from src.service.ContentWorkFlowManager import ContentWorkFlowManager
import asyncio


def run_scraper_en_thread(
    scraper_tasks: dict,
    scraper_running: dict,
    task_id: str,
    max_duration_seconds: float | None = None,
    show_type: str | None = None
):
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
        resultado = loop.run_until_complete(
            ContentWorkFlowManager(max_duration_seconds=max_duration_seconds, TypeShow=show_type)
        )

        # Con el loop actual, la única forma de terminar es por tiempo
        # agotado (o una excepción). Si en el futuro agregas otra condición
        # de parada natural, distíngela aquí.
        scraper_tasks[task_id]["status"] = "stopped_by_timeout"
        scraper_tasks[task_id]["result"] = resultado

    except Exception as e:
        scraper_tasks[task_id]["status"] = "error"
        scraper_tasks[task_id]["error"] = str(e)
    finally:
        scraper_running["activo"] = False
        loop.close()