import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://reqres.in/api")
DEFAULT_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
}
AUTH_TOKEN = os.getenv("AUTH_TOKEN", "")