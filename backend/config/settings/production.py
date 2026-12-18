"""
Production settings for Companion OS.
Used on Railway. Never used locally.
DEBUG is False — errors never shown to users, logged internally only.
"""
from .base import *

DEBUG = False

# Only allow the real domain — set this when Railway gives you the URL
ALLOWED_HOSTS = [h.strip() for h in os.environ.get("ALLOWED_HOSTS", "").split(",") if h.strip()]

# Django 4.2 requires this for POST requests (login, forms, chat).
# Without it, every form submission returns 403 Forbidden.
# Must include https:// prefix. Must match the exact domain users visit.
CSRF_TRUSTED_ORIGINS = [f"https://{host}" for host in ALLOWED_HOSTS]

# Production database — Railway injects DATABASE_URL automatically
import dj_database_url
DATABASES = {
    "default": dj_database_url.config(
        env="DATABASE_URL",
        conn_max_age=600,
        ssl_require=True,
    )
}

# Security headers — these protect against common web attacks
#
# SECURE_SSL_REDIRECT is OFF because Railway handles SSL at the proxy level.
# Railway forwards plain HTTP internally to your app. If Django redirects those
# to HTTPS, Railway's health check fails and kills the container.
# Railway's proxy already enforces HTTPS for external users.
SECURE_SSL_REDIRECT = False
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Static files served by WhiteNoise (no separate file server needed on Railway)
MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {"BACKEND": "whitenoise.storage.CompressedStaticFilesStorage"},
}

# Logging — Railway captures stdout. This gives us errors and warnings in the Railway log viewer.
# Not a full logging stack. Enough to see what is breaking and when.
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "simple": {
            "format": "{levelname} {asctime} {module}: {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "WARNING",
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": "ERROR",
            "propagate": False,
        },
        "apps": {
            "handlers": ["console"],
            "level": "WARNING",
            "propagate": False,
        },
    },
}
