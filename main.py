from fastapi import FastAPI
from src.routes.scraper_rout import router

app = FastAPI(
    title="Mi API",
    description="Primera API con FastAPI",
    version="0.1.0"
)

app.include_router(router)

