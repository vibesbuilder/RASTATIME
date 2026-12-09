from os import environ, getenv
from pathlib import Path
from typing import Optional

from .. import PACKAGE, VERSION

API_VERSION = "2.0.0"

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = getenv("RASTATIME_DEBUG", "false").lower() == "true"

# Application definition

INSTALLED_APPS = [
    "rastatime_api.legacy",
    "rastatime_api.core",
    "rastatime_api.history",
    "rastatime_api.storage",
    "rastatime_api.podcasts",
    "rastatime_api.schedule",
    "rastatime_api.soundcard",  # T13.1 — soundcard settings persistence
    "rastatime_api.linein",  # T14.1 — line-in source persistence
    "rastatime_api.song_request",  # SR Phase 1 — listener song requests
    "rastatime_api.preflight",  # T-B4-2 — pre-flight schedule warnings (line-in device missing etc.)
    "rastatime_api.playback",  # T19.1 — normalized playback event record
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "django_filters",
    "drf_spectacular",
    "corsheaders",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "rastatime_api.urls"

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

WSGI_APPLICATION = "rastatime_api.wsgi.application"

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/3.2/howto/static-files/

STATIC_URL = "/api/v2/static/"

# Default primary key field type
# https://docs.djangoproject.com/en/3.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/
#
# T20.1 — English is the canonical RASTATIME system locale (ADR-004).
# All settings modules inherit these values from this shared base.
# German UI strings are layered on top via Django's translation framework
# (T20.2 adds the German locale scaffolding).

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# Project-level locale directory — contains German (and future) .po/.mo files
# for RASTATIME-specific Django strings.
# Path: backend/api/locale/  (two levels above this settings package)
LOCALE_PATHS = [Path(__file__).resolve().parents[2] / "locale"]


# Password validation
# https://docs.djangoproject.com/en/3.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        # RASTATIME 2026-12-09 - the same minimum as the legacy password policy
        # (Application_Model_PasswordPolicy, default 12); only createsuperuser
        # and changepassword run these, the web UI sets passwords in PHP.
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
        "OPTIONS": {"min_length": 12},
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Logging
# https://docs.djangoproject.com/en/3.2/topics/logging/#configuring-logging


def setup_logger(log_filepath: Optional[str]):
    logging_handlers = {
        "console": {
            "level": "INFO",
            "class": "logging.StreamHandler",
            # RASTATIME 2026-08-30: explicit stdout — StreamHandler's
            # default is stderr, which PowerShell flags as
            # NativeCommandError noise for every INFO line when the
            # playout (which imports these settings via Django) runs
            # with merged streams (BACKLOG "NativeCommandError-Noise").
            "stream": "ext://sys.stdout",
            "formatter": "simple",
        },
    }

    if log_filepath is not None:
        logging_handlers["file"] = {
            "level": "DEBUG",
            "class": "logging.FileHandler",
            "filename": log_filepath,
            "formatter": "verbose",
        }

    return {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "simple": {
                # RASTATIME 2026-08-30: asctime + name added so the
                # single console line is self-sufficient — the
                # duplicate timestamped line via the root logger is
                # gone now that "rastatime_api" no longer propagates.
                "format": "{asctime} {levelname} {name}: {message}",
                "style": "{",
            },
            "verbose": {
                "format": "{asctime} {module} {levelname} {message}",
                "style": "{",
            },
        },
        "handlers": logging_handlers,
        "loggers": {
            "django": {
                "handlers": logging_handlers.keys(),
                "level": "INFO",
                "propagate": True,
            },
            "rastatime_api": {
                "handlers": logging_handlers.keys(),
                "level": "INFO",
                # RASTATIME 2026-08-30: no propagation — in the playout
                # process the root logger carries its own stdout handler
                # (logging.basicConfig in rastatime_playout.__main__),
                # so propagate=True emitted every rastatime_api record
                # TWICE (once per handler, one of them on stderr).
                "propagate": False,
            },
        },
    }


# Rest Framework
# https://www.django-rest-framework.org/api-guide/settings/

renderer_classes = ["rest_framework.renderers.JSONRenderer"]
if DEBUG:
    renderer_classes += ["rest_framework.renderers.BrowsableAPIRenderer"]

REST_FRAMEWORK = {
    "DEFAULT_RENDERER_CLASSES": renderer_classes,
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.BasicAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": [
        "rastatime_api.permissions.IsSystemTokenOrUser",
    ],
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
    ],
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "URL_FIELD_NAME": "item_url",
    # RASTATIME 2026-06-07 — Song Requests.  Per-IP rates for the public
    # intake throttles.  Applied only on the song-request endpoints via
    # explicit throttle_classes (NOT set as a global default, so every
    # other endpoint is unaffected).
    "DEFAULT_THROTTLE_RATES": {
        "song_request_search": "60/min",
        "song_request_submit": "5/hour",
    },
    # RASTATIME 2026-10-25 - throttle by REMOTE_ADDR: waitress sets it to the
    # client the local Apache saw (waitress_serve.PROXY_OPTIONS).  Without
    # this, DRF keyed on the whole X-Forwarded-For chain, whose first entries
    # the client can forge.
    "NUM_PROXIES": 0,
}

# Auth
# https://docs.djangoproject.com/en/3.2/topics/auth/customizing/#substituting-a-custom-user-model

AUTH_USER_MODEL = "core.User"

# Spectacular
# https://drf-spectacular.readthedocs.io/en/latest/settings.html

SPECTACULAR_ENUM_NAME_OVERRIDES = {
    "FileImportStatusEnum": "rastatime_api.storage.models.File.ImportStatus",
    "PlaylistContentKindEnum": "rastatime_api.schedule.models.PlaylistContent.Kind",
    "SmartBlockKindEnum": "rastatime_api.schedule.models.SmartBlock.Kind",
}

SPECTACULAR_SETTINGS = {
    "TITLE": "RASTATIME API",
    "DESCRIPTION": "Radio Broadcast & Automation Platform",
    "VERSION": API_VERSION,
    "ENUM_NAME_OVERRIDES": SPECTACULAR_ENUM_NAME_OVERRIDES,
}

# Sentry
# https://docs.sentry.io/platforms/python/guides/django/
if "SENTRY_DSN" in environ:
    # pylint: disable=import-outside-toplevel
    import sentry_sdk
    from sentry_sdk.integrations.django import DjangoIntegration

    sentry_sdk.init(
        traces_sample_rate=1.0,
        release=f"{PACKAGE}@{VERSION}",
        integrations=[
            DjangoIntegration(),
        ],
    )
