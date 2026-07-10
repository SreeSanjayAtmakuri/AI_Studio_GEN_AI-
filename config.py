import os

from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)

HF_TOKEN = os.getenv(
    "HF_TOKEN"
)

GEMINI_MODEL = "gemini-2.5-flash"

HF_CHAT_MODEL = "google/gemma-2-2b-it"

HF_IMAGE_MODEL = "black-forest-labs/FLUX.1-schnell"