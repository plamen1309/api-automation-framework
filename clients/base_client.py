import logging
import requests
from config import BASE_URL, DEFAULT_HEADERS, AUTH_TOKEN

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)


class BaseClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update(DEFAULT_HEADERS)
        if AUTH_TOKEN:
            self.session.headers["Authorization"] = f"Bearer {AUTH_TOKEN}"

    def get(self, endpoint, params=None):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"GET {url} | params={params}")
        response = self.session.get(url, params=params)
        logger.info(f"Response: {response.status_code}")
        return response

    def post(self, endpoint, payload=None):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"POST {url} | body={payload}")
        response = self.session.post(url, json=payload)
        logger.info(f"Response: {response.status_code}")
        return response

    def put(self, endpoint, payload=None):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PUT {url} | body={payload}")
        response = self.session.put(url, json=payload)
        logger.info(f"Response: {response.status_code}")
        return response

    def delete(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"DELETE {url}")
        response = self.session.delete(url)
        logger.info(f"Response: {response.status_code}")
        return response