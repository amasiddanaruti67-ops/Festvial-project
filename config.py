import os
from pathlib import Path

from dotenv import load_dotenv


load_dotenv()


BASE_DIR = Path(__file__).resolve().parent
INSTANCE_DIR = BASE_DIR / "instance"


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "local-development-key-change-me")
    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + str(INSTANCE_DIR / "eventsphere.db").replace("\\", "/")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = str(
        BASE_DIR / "app" / "static" / "images" / "uploads"
    )
    ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
    MAX_CONTENT_LENGTH = 5 * 1024 * 1024

    INITIAL_LOCATIONS_BY_STATE = {
        "Karnataka": [
            "Bengaluru Urban",
            "Mysuru",
            "Vijayapura",
            "Belagavi",
            "Dharwad",
            "Hubballi",
            "Bagalkot",
        ]
    }
    PROFILE_LOCATIONS = {
        "Bengaluru": "Bengaluru Urban",
        "Mysuru": "Mysuru",
        "Vijayapura": "Vijayapura",
        "Belagavi": "Belagavi",
        "Dharwad": "Dharwad",
        "Hubballi": "Dharwad",
        "Bagalkot": "Bagalkot",
    }
