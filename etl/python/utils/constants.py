from os import getenv

API_BASE_URL = getenv("API_BASE_URL", "http://localhost:8000/")
API_ENDPOINT = "clin_trials/"
PAGE_SIZE = 1000
DATA_PATH = "data/"
BRONZE_FOLDER = "bronze/"
SILVER_FOLDER = "silver/"