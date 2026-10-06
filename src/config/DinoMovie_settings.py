import os
from dotenv import load_dotenv

load_dotenv()

DINOMOVIE_API_BASE_URL = os.environ.get("DINOMOVIE_API_BASE_URL", "https://dino-peliculas-backend.onrender.com/api")
DINOMOVIE_API_KEY = os.environ.get("DINOMOVIE_API_KEY", "YOUR_API_KEY")
