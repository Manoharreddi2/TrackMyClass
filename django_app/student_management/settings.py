# ==============================================
# Django Project Settings
# ==============================================
# This file configures the Django project including:
# - MySQL database connection (via .env)
# - Installed apps and middleware
# - Authentication redirect URLs
# ==============================================

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file (located in project root)
load_dotenv(os.path.join(Path(__file__).resolve().parent.parent.parent, '.env'))

# Base directory of the Django project
BASE_DIR = Path(__file__).resolve().parent.parent

# ---- Security Settings ----
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'fallback-secret-key')
DEBUG = os.getenv('DJANGO_DEBUG', 'True').lower() == 'true'
ALLOWED_HOSTS = ['*']  # Allow all hosts in development


# ---- Installed Applications ----
INSTALLED_APPS = [
    'django.contrib.admin',          # Admin panel
    'django.contrib.auth',           # Authentication framework
    'django.contrib.contenttypes',   # Content type framework
    'django.contrib.sessions',       # Session framework
    'django.contrib.messages',       # Messaging framework
    'django.contrib.staticfiles',    # Static file handling
    'students',                      # Our custom students app
]


# ---- Middleware ----
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


# ---- URL Configuration ----
ROOT_URLCONF = 'student_management.urls'


# ---- Template Settings ----
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # Templates are in app-level directories
        'APP_DIRS': True,  # Auto-discover templates in app folders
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


# ---- WSGI Application ----
WSGI_APPLICATION = 'student_management.wsgi.application'


# ---- Database Configuration (MySQL) ----
# Reads credentials from .env file for security
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',     # MySQL backend
        'NAME': os.getenv('DB_NAME', 'student_management_db'),
        'USER': os.getenv('DB_USER', 'root'),
        'PASSWORD': os.getenv('DB_PASSWORD', 'password'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '3306'),
        'OPTIONS': {
            'charset': 'utf8mb4',  # Full Unicode support
        },
    }
}


# ---- Password Validation ----
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# ---- Internationalization ----
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'  # Indian Standard Time
USE_I18N = True
USE_TZ = True


# ---- Static Files ----
STATIC_URL = 'static/'


# ---- Default Primary Key Type ----
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


# ---- Authentication Redirect URLs ----
# Where to redirect after login/logout
LOGIN_URL = '/login/'              # Redirect here if not logged in
LOGIN_REDIRECT_URL = '/home/'      # Redirect here after successful login
LOGOUT_REDIRECT_URL = '/login/'    # Redirect here after logout
