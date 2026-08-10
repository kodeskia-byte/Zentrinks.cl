# config.py
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SQLALCHEMY_DATABASE_URI = os.environ.get(
    "DATABASE_URL",
    "sqlite:///" + os.path.join(BASE_DIR, "kodesk.db"),
)
# Render Postgres sometimes uses postgres:// — SQLAlchemy expects postgresql://
if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
    SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace("postgres://", "postgresql://", 1)

SQLALCHEMY_TRACK_MODIFICATIONS = False
SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-in-production")
WHATSAPP_PHONE = os.environ.get("WHATSAPP_PHONE", "56920576206")
STORE_NAME = os.environ.get("STORE_NAME", "Zentriks")
