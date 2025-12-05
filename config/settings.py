
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-$xxaw7r2ciavwjno15hy#^beo3=r_^rmtcg5kc4f5$im#(wfno'

DEBUG = False
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# Application definition

INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'accounts.apps.AccountsConfig',
    'products',
    'orders',
    'coupons',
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


ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'digital_assets_db2',
        'USER': 'postgres',
        'PASSWORD': '12345678',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}



# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

AUTH_USER_MODEL = 'accounts.User'

JAZZMIN_SETTINGS = {
    "site_title": "مدیریت فروشگاه فایل",
    "site_header": "پنل مدیریت فروشگاه فایل",
    "site_brand": "فروشگاه فایل",
    "welcome_sign": "خوش آمدید به پنل مدیریت",
    "copyright": "دانشجو :)",
    "show_ui_builder": False,

    "topmenu_links": [
        {"name": "سایت", "url": "products:product_list", "new_window": False},
        {"app": "products"},
        {"app": "orders"},
        {"app": "accounts"},
    ],

    "order_with_respect_to": [
        "accounts",
        "products",
        "orders",
        "coupons",
    ],

    "icons": {
        "accounts.User": "fas fa-user",
        "products.Product": "fas fa-file-alt",
        "orders.Order": "fas fa-shopping-cart",
        "orders.Download": "fas fa-download",
        "coupons.Coupon": "fas fa-ticket-alt",
    },
}

LOGIN_URL = 'accounts:login'
LOGIN_REDIRECT_URL = 'products:product_list'
LOGOUT_REDIRECT_URL = 'products:product_list'

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
import os

LOG_LEVEL = "INFO"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,

    "formatters": {
        "simple":  {"format": "[{levelname}] {name}: {message}", "style": "{"},
        "verbose": {"format": "{asctime} [{levelname}] {name}: {message}", "style": "{"},
    },

    "handlers": {
        "console": {"class": "logging.StreamHandler", "formatter": "simple"},
        "file": {
            "class": "logging.FileHandler",
            "filename": os.path.join(BASE_DIR, "app.log"),
            "formatter": "verbose",
            "encoding": "utf-8",
        },
    },


    "root": {
        "handlers": ["console", "file"],
        "level": LOG_LEVEL,
    },

    "loggers": {

        "accounts": {"handlers": ["console", "file"], "level": LOG_LEVEL, "propagate": False},
        "products": {"handlers": ["console", "file"], "level": LOG_LEVEL, "propagate": False},
        "orders":   {"handlers": ["console", "file"], "level": LOG_LEVEL, "propagate": False},
        "coupons":  {"handlers": ["console", "file"], "level": LOG_LEVEL, "propagate": False},
        "config":   {"handlers": ["console", "file"], "level": LOG_LEVEL, "propagate": False},
    },
}
