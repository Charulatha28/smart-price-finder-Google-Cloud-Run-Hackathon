import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

if not GEMINI_API_KEY:
    print(" Warning: GEMINI_API_KEY is missing in .env")

if not GOOGLE_MAPS_API_KEY:
    print(" Warning: GOOGLE_MAPS_API_KEY is missing in .env")
