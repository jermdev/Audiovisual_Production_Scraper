import os
import logging
from datetime import datetime
from typing import Any

from src.client.DinoMovieClient import DinoMovieClient
from src.model.Show import Show
from src.config.database.monogo_conexion import get_movies_collection

logger = logging.getLogger(__name__)


class RegistrarMovieService:
    def __init__(self, client: DinoMovieClient | None = None):
        self._client = client
        self._movies_collection = None
        self._collection_name = os.getenv("MOVIE_COLLECTION", "movies")

        try:
            self._movies_collection = get_movies_collection()
        except Exception as exc:
            logger.info(
                "No se pudo configurar la colección de películas en MongoDB. "
                "Solo se intentará el registro remoto si está configurado. %s",
                exc,
            )

        if self._client is None:
            try:
                self._client = DinoMovieClient()
            except ValueError:
                self._client = None

    def _build_document(self, show: Show) -> dict:
        document = show.to_dict()
        document["stream_url"] = show.get_stream_url()
        document["registered_at"] = datetime.utcnow().isoformat() + "Z"
        if hasattr(show, "subtitules_url"):
            document["subtitules_url"] = getattr(show, "subtitules_url")
        return document

    async def registrar_show(self, show: Show) -> dict:
        result = {
            "title": show.title,
            "has_remote_client": self._client is not None,
            "registered_in_db": False,
            "remote_response": None,
            "errors": [],
        }

        if self._movies_collection is not None:
            try:
                document = self._build_document(show)
                insert_result = self._movies_collection.insert_one(document)
                result["registered_in_db"] = True
                result["db_id"] = str(insert_result.inserted_id)
            except Exception as exc:
                logger.error("Error registrando película en MongoDB: %s", exc)
                result["errors"].append(f"mongodb: {exc}")

        if self._client is not None:
            try:
                result["remote_response"] = await self._client.register_movie(show)
            except Exception as exc:
                logger.error("Error registrando película remotamente: %s", exc)
                result["errors"].append(f"remote: {exc}")

        if not self._movies_collection and self._client is None:
            result["errors"].append(
                "No se encontró configuración para registrar la película: configure MOVIE_COLLECTION/DATABASE_URL o DINO_MOVIE_REGISTER_URL"
            )

        return result
