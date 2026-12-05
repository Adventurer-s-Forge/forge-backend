import os
from dotenv import load_dotenv

load_dotenv()

FIREBASE_PROJECT_ID: str = os.environ.get("FIREBASE_PROJECT_ID")
if FIREBASE_PROJECT_ID is None:
    FIREBASE_PROJECT_ID: str = os.environ.get("FIREBASE_PROJECT_ID", "adv-forge")

REDIS_URL: str = os.environ.get("REDIS_URL")
if REDIS_URL is None:
    REDIS_URL: str = os.environ.get("REDIS_URL", "redis://localhost:6379/0")

cors_origin_env_var: str = os.environ.get("CORS_ORIGINS")
if cors_origin_env_var is None:
    cors_origin_env_var: str = os.environ.get("CORS_ORIGINS", "http://localhost:5173")

CORS_ORIGINS: list[str] = [
    origin.strip()
    for origin in cors_origin_env_var.split(",")
    if origin.strip()
]
# CORS_ORIGINS: list[str] = [
#     origin.strip()
#     for origin in os.environ.get("CORS_ORIGINS").split(",")
#     if origin.strip()
# ]
