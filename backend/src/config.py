import os

from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

SERVER_API_KEY = os.getenv("SERVER_API_KEY")

PORT = int(os.getenv("PORT"))

GEMINI_MODEL = "gemini-2.5-flash-lite"


API_VERSION = "v0"

ERROR_MESSAGE = "We are facing an issue, please try after sometimes."
