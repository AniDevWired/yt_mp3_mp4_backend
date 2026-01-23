import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DOWNLOAD_DIR = BASE_DIR/'downloads'
DOWNLOAD_DIR.mkdir(exist_ok=True)

REDIS_URL = os.getenv('REDIS_URL', "redis://localhost:6379")

MAX_CONCURRENT_JOB = 1