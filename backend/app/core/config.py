
import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME = os.getenv("APP_NAME", "WAVENET")
    APP_ENV = os.getenv("APP_ENV", "development")

    SECRET_KEY = os.getenv("SECRET_KEY", "")

    MYSQL_HOST = os.getenv("MYSQL_HOST", "127.0.0.1")
    MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3306"))
    MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "wavenet_db")
    MYSQL_USER = os.getenv("MYSQL_USER", "wavenet_app")
    MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "")

settings = Settings()