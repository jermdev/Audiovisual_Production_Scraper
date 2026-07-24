import os
from dotenv import load_dotenv

load_dotenv()

SENDER = os.getenv('SENDER')
ADDRESSEE = os.getenv('ADDRESSEE')