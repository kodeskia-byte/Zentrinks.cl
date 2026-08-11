# config.py
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Render / production detection
IS_PRODUCTION = (
    os.environ.get("FLASK_ENV") == "production"
    or os.environ.get("RENDER") == "true"
    or os.environ.get("FORCE_HTTPS", "").lower() in ("1", "true", "yes")
)

SQLALCHEMY_DATABASE_URI = os.environ.get(
    "DATABASE_URL",
    "sqlite:///" + os.path.join(BASE_DIR, "zentriks.db"),
)
# Render Postgres sometimes uses postgres:// — SQLAlchemy expects postgresql://
if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
    SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace("postgres://", "postgresql://", 1)

SQLALCHEMY_TRACK_MODIFICATIONS = False
SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-in-production")
WHATSAPP_PHONE = os.environ.get("WHATSAPP_PHONE", "56920576206")
STORE_NAME = os.environ.get("STORE_NAME", "Zentriks")

# Analytics (optional) — e.g. G-XXXXXXXX
GA_MEASUREMENT_ID = os.environ.get("GA_MEASUREMENT_ID", "").strip()

# HTTPS / cookies (secure in production; local HTTP stays usable)
PREFERRED_URL_SCHEME = "https" if IS_PRODUCTION else "http"
SESSION_COOKIE_SECURE = IS_PRODUCTION
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
REMEMBER_COOKIE_SECURE = IS_PRODUCTION
REMEMBER_COOKIE_HTTPONLY = True
REMEMBER_COOKIE_SAMESITE = "Lax"
WTF_CSRF_TIME_LIMIT = None  # token válido durante la sesión
