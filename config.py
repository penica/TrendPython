import os

try:
    from dotenv import load_dotenv
except ImportError:
    load_dotenv = None

if load_dotenv:
    load_dotenv()


# Base URL for the Vision One EU region API. Can be overridden via env.
BASE_URL = os.getenv("VISION_ONE_BASE_URL", "https://api.eu.xdr.trendmicro.com/")

# API key (token). Always load from env to avoid hardcoding secrets.
API_KEY = os.getenv("VISION_ONE_API_KEY")
