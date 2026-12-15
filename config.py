import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", "sqlite:///" + os.path.join(BASE_DIR, "data.db")
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WALLPAPER_DIR = os.path.join(BASE_DIR, "static", "allwallpaper")
    ALLOWED_WALLPAPER_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
