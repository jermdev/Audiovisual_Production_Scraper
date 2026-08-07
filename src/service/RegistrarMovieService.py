from src.model.movie import Movie
from src.client.DinoMovieClient import DinoMovieClient

class RegistrarMovieService:
    def __init__(self,):
        self.client = DinoMovieClient("YOUR_API_KEY")  # Replace with your actual API key

    async def register_movie(self, movie_data: Movie):
        try:
            response = await self.client.create_movie(movie_data)
            return response
        except Exception as e:
            print(f"Error registering movie: {e}")
            return None
       