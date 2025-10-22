
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ALLOWED_HOSTS = os.getenv("DJANGO_ALLOWED_HOSTS", "localhost").split(",")
SECRET_KEY = '1111'
DEBUG = True
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'news',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'news_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'news_project.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'news_db',
        'USER': 'root',
        'PASSWORD': '1111',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}


# MariaDB example (commented). To use MariaDB:
# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.mysql',
#         'NAME': 'news_db',
#         'USER': 'news_user',
#         'PASSWORD': 'news_password',
#         'HOST': '127.0.0.1',
#         'PORT': '3306',
#     }
# }

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

AUTH_USER_MODEL = 'news.CustomUser'

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
DEFAULT_FROM_EMAIL = 'webmaster@example.com'


# --- Additional deployment-friendly settings ---
# Read X (Twitter) bearer token from environment; leave blank for dev
import os as _os
X_API_BEARER_TOKEN = _os.environ.get('X_API_BEARER_TOKEN', '')

# Optional MariaDB configuration switch.
# Set environment variable USE_MARIADB=1 and provide MARIADB_* env vars to enable MariaDB.
USE_MARIADB = _os.environ.get('USE_MARIADB', '0') == '1'
if USE_MARIADB:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': _os.environ.get('MARIADB_NAME', 'news_db'),
            'USER': _os.environ.get('MARIADB_USER', 'root'),
            'PASSWORD': _os.environ.get('MARIADB_PASSWORD', '1111'),
            'HOST': _os.environ.get('MARIADB_HOST', '127.0.0.1'),
            'PORT': _os.environ.get('MARIADB_PORT', '3306'),
        }
    }
# End additional settings


LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'
