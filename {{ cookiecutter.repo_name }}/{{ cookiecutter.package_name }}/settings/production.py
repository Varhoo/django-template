from .basic import *  # pylint: disable=wildcard-import,unused-wildcard-import

DEBUG = False

 # Fill valid domain
ALLOWED_HOSTS = ["*"]
# Fill url of project, example https://www.varhoo.cz
CSRF_TRUSTED_ORIGINS = ["https://www.varhoo.cz"]

# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "localhost",
        },
    },
}
