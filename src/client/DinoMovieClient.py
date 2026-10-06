import aiohttp
from src.config.DinoMovie_settings import DINOMOVIE_API_BASE_URL


class DinoMovieClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = DINOMOVIE_API_BASE_URL
        self._session = None

    async def get_sesion(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            self._session = aiohttp.ClientSession(headers=headers)
        return self._session

    async def close(self):
        if self._session and not self._session.closed:
            await self._session.close()

    async def create_movie(self, movie_data):
        url = f"{self.base_url}/movies"

        bodyMovie = {
            "title": movie_data.title,
            "description": movie_data.description,
            "urlHorizontalPoster": movie_data.poster_horizontal_url,
            "urlVerticalPoster": movie_data.poster_vertical_url,
            "urlMedia": movie_data.get_stream_url(),
            "categories": movie_data.categorys,
            "originalNumIdFromOriginalSource": movie_data.original_id,
            "originalAlphIdFromOriginalSource": movie_data.alfaNumeric_id,
            "subtitles": movie_data.subtitules_url or "",
        }

        session = await self.get_sesion()

        
        async with session.post(url, json=bodyMovie) as response:
            if response.status == 201:
                return await response.json()
            else:
                response.raise_for_status()

    async def updateMovieMediaUrl(self, id: str, newUrlMedia: str):

        requestUrl = f"{self.base_url}/movie/"+id
        session = await self.get_sesion()

        async with session.patch(requestUrl, json={"urlMedia": newUrlMedia}) as response:
            response.raise_for_status()

            if response.status==204:
                return None
            return await response.json()