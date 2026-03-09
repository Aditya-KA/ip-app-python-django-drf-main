# ──────────────────────────────────────────────
# Django settings — single-project layout
# ──────────────────────────────────────────────
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY",
    "dev-insecure-key-change-me-in-production",
)

# Debug is on unless we're explicitly in production
APP_ENV = os.environ.get("APP_ENV", os.environ.get("ENV", "development"))
DEBUG = APP_ENV != "production"

ALLOWED_HOSTS = ["*"]

# ──────────────────────────────────────────────
# Installed apps
# ──────────────────────────────────────────────
INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
    "rest_framework",
]

# ──────────────────────────────────────────────
# Middleware — includes our request counter
# ──────────────────────────────────────────────
MIDDLEWARE = [
    "ipapp.views.RequestCounterMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "ipapp.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
            ],
        },
    },
]

WSGI_APPLICATION = "ipapp.wsgi.application"

DATABASES = {}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ──────────────────────────────────────────────
# Django REST Framework
# ──────────────────────────────────────────────
REST_FRAMEWORK = {
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
    ],
    "UNAUTHENTICATED_USER": None,
}
