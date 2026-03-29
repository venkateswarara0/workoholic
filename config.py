import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret-key")
    DB_SERVER = os.getenv("DB_SERVER")
    DB_DATABASE = os.getenv("DB_DATABASE")
    DB_DRIVER = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")
    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "static/uploads/work_files")
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    TRACKER_INTERVAL = int(os.getenv("TRACKER_INTERVAL", "10"))