import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Config:
    """Application Configuration"""

    # Flask Secret Key
    SECRET_KEY = os.getenv("SECRET_KEY")

    # MongoDB Atlas Connection URI
    MONGO_URI = os.getenv("MONGO_URI")