"""
This file loads in the environment variables from a .env file using dotenv.  This was done so that different URLs can be used for the REDIS_URL AND CORS_ORIGIN, depending on whether the application is running locally or in the Render hosting environment [7] [8].

There is also logic to fall back to the local environment values if nothing is read from the environment variables.  This is done so the CI/CD pipeline tests still work without needing to push the .env file to the repo [9].
"""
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