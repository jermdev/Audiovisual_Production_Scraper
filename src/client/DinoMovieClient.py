import os
import aiohttp
from typing import Any


class DinoMovieClient:
    def __init__(
        self,
        base_url: str | None = None,
        register_path: str | None = None,
        auth_token: str | None = None,
        timeout: int = 10,
    ):
        self.base_url = (base_url or os.getenv("DINO_MOVIE_REGISTER_URL") or "").strip()
        if not self.base_url:
            raise ValueError("DINO_MOVIE_REGISTER_URL is not configured")

        self.register_path = (
            register_path
            or os.getenv("DINO_MOVIE_REGISTER_PATH", "")
        ).strip()
        self.auth_token = auth_token or os.getenv("DINO_MOVIE_REGISTER_TOKEN")
        self.timeout = timeout

    def registration_url(self) -> str:
        url = self.base_url.rstrip("/")
        if self.register_path:
            url = f"{url}/{self.register_path.lstrip('/')}"
        return url

    def _normalize_payload(self, movie: Any) -> dict:
        if hasattr(movie, "to_dict"):
            return movie.to_dict()
        if isinstance(movie, dict):
            return movie

        payload = {}
        for key in dir(movie):
            if key.startswith("_"):
                continue
            value = getattr(movie, key)
            if callable(value):
                continue
            payload[key] = value
        return payload

    async def register_movie(self, movie: Any) -> dict:
        payload = self._normalize_payload(movie)
        url = self.registration_url()
        print(f"DinoMovieClient: Enviando registro al endpoint {url}")
        headers = {"Content-Type": "application/json"}
        if self.auth_token:
            headers["Authorization"] = f"Bearer {self.auth_token}"

        async with aiohttp.ClientSession() as session:
            timeout = aiohttp.ClientTimeout(total=self.timeout)
            async with session.post(url, json=payload, headers=headers, timeout=timeout) as response:
                response_text = await response.text()
                if response.status >= 400:
                    raise RuntimeError(
                        f"DinoMovieClient POST {url} failed with status {response.status}: {response_text}"
                    )
                try:
                    return await response.json()
                except ValueError:
                    return {"status": "success", "http_status": response.status, "body": response_text}
