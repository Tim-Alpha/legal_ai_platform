import os
from datetime import timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "unsafe-dev-secret-key")

DEBUG = os.getenv("DJANGO_DEBUG", "True") == "True"

ALLOWED_HOSTS = os.getenv("DJANGO_ALLOWED_HOSTS", "*").split(",")

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "rest_framework_simplejwt",
    "drf_spectacular",
    "apps.common",
    "apps.organizations",
    "apps.users",
    "apps.documents",
    "apps.chat",
    "apps.audit",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "apps.common.middleware.RequestLoggingMiddleware",
    "apps.common.middleware.GlobalExceptionMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("POSTGRES_DB", "legal-ai"),
        "USER": os.getenv("POSTGRES_USER", "alpha"),
        "PASSWORD": os.getenv("POSTGRES_PASSWORD", "alpha"),
        "HOST": os.getenv("POSTGRES_HOST", "localhost"),
        "PORT": os.getenv("POSTGRES_PORT", "5432"),
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.BasicAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    # Force JSON-only API for both input and output.
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
    ],
    "DEFAULT_PARSER_CLASSES": [
        "rest_framework.parsers.JSONParser",
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=1),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
}

SPECTACULAR_SETTINGS = {
    "TITLE": "Legal Document Chat Platform API",
    "DESCRIPTION": """
    Internal legal tool for document versioning, RBAC, and AI-powered chat.
    
    ## Authentication
    
    This API uses JWT (JSON Web Tokens) for authentication. To authenticate:
    
    1. Obtain a token by calling `POST /api/token/` with your username and password
    2. Include the token in subsequent requests: `Authorization: Bearer <token>`
    3. Use the refresh endpoint to get a new access token when it expires
    
    ## Roles & Permissions
    
    - **Admin**: Full access - can manage users, organizations, upload documents, and query AI
    - **Lawyer**: Can upload documents, create versions, and query AI
    - **Viewer**: Read-only access - can view documents and chat history, but cannot upload or query
    
    ## Organization Scoping
    
    All resources (documents, users, chats) are scoped to organizations. Users can only access
    resources from their own organization. Admins can see all organizations.
    """,
    "VERSION": "1.0.0",
    # Do not include the schema endpoint itself in the generated schema,
    # so it does not show up as an API operation in the docs.
    "SERVE_INCLUDE_SCHEMA": False,
    # Allow anyone to view the docs (but API endpoints still require auth)
    "SERVE_PERMISSIONS": ["rest_framework.permissions.AllowAny"],
    "SERVE_AUTHENTICATION": ["rest_framework.authentication.SessionAuthentication"],
    # JWT authentication scheme for Swagger UI
    "APPEND_COMPONENTS": {
        "securitySchemes": {
            "Bearer": {
                "type": "http",
                "scheme": "bearer",
                "bearerFormat": "JWT",
                "description": "JWT token obtained from /api/token/ endpoint. Format: Bearer <token>",
            }
        }
    },
    # Apply JWT auth to all endpoints by default
    "SECURITY": [{"Bearer": []}],
    # Better schema generation
    "SCHEMA_PATH_PREFIX": "/api/",
    "TAGS": [
        {"name": "Authentication", "description": "JWT token endpoints"},
        {"name": "Organizations", "description": "Organization management"},
        {"name": "Users", "description": "User and membership management"},
        {"name": "Documents", "description": "Document and version management"},
        {"name": "Chat", "description": "AI-powered document chat"},
        {"name": "Health", "description": "System health check"},
    ],
}

from config.logging import LOGGING  # noqa: E402,F401


