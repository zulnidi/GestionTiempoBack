"""Ajustes para pruebas: SQLite en memoria, sin PostgreSQL ni .env."""
import os

os.environ.setdefault('DJANGO_SECRET_KEY', 'clave-solo-para-pruebas-con-longitud-suficiente-0123456789')
os.environ.setdefault('DB_PASSWORD', 'no-se-usa')

from config.settings import *  # noqa: E402,F401,F403

DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}}
PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']  # rápido y solo en tests
REST_FRAMEWORK = {**REST_FRAMEWORK, 'DEFAULT_THROTTLE_CLASSES': []}  # noqa: F405
