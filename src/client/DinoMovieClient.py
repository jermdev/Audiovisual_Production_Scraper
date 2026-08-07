import aiohttp
from src.config.DinoMovie_settings import DINOMOVIE_API_BASE_URL


class DinoMovieClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = DINOMOVIE_API_BASE_URL

    async def create_movie(self, movie_data):
        url = f"{self.base_url}/movies"
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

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

        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=bodyMovie) as response:
                if response.status == 201:
                    return await response.json()
                else:
                    response.raise_for_status()

   