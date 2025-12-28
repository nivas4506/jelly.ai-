# Configuration settings for the Jelly AI backend

DATABASE_URL = "sqlite:///jelly_ai.db"
SECRET_KEY = "your_secret_key_here"
DEBUG = True

# API settings
API_VERSION = "v1"
API_PREFIX = f"/api/{API_VERSION}"

# CORS settings
CORS_ORIGINS = [
    "http://localhost:3000",
    "https://your-production-url.com"
]

# Logging settings
LOGGING_LEVEL = "INFO"
LOGGING_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Other settings
MAX_REQUEST_SIZE = 10 * 1024 * 1024  # 10 MB
TIMEOUT = 30  # seconds