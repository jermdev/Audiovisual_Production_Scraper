import asyncio
from src.service.ContentWorkFlowManager import ContentWorkFlowManager

async def main():
    max_duration_seconds = 3600
    show_type = "movie"

    print("Iniciando scraper...")
    print(f"Duración máxima: {max_duration_seconds}s")

    resultado = await ContentWorkFlowManager(
        max_duration_seconds=max_duration_seconds,
        TypeShow=show_type
    )

    print("Scraper finalizado.")
    print(f"Resultado: {resultado}")


if __name__ == "__main__":
    asyncio.run(main())