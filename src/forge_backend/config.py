import os
from dotenv import load_dotenv

load_dotenv()

#FIREBASE_PROJECT_ID: str = os.environ.get("FIREBASE_PROJECT_ID", "adv-forge")
FIREBASE_PROJECT_ID: str = os.environ.get("FIREBASE_PROJECT_ID")

#REDIS_URL: str = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
#REDIS_URL: str = os.environ.get("REDIS_URL", "redis://forge-redis:6379")
REDIS_URL: str = os.environ.get("REDIS_URL")

#for origin in os.environ.get("CORS_ORIGINS", "http://localhost:5173").split(",")
CORS_ORIGINS: list[str] = [
    origin.strip()
    for origin in os.environ.get("CORS_ORIGINS").split(",")
    if origin.strip()
]
