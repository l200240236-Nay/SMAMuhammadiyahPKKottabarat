import os
from pathlib import Path
import dj_database_url
from dotenv import load_dotenv
BASE_DIR=Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR/".env")
def env_list(k,d=""): return [x for x in os.getenv(k,d).split(",") if x]
DEBUG=os.getenv("DEBUG")=="True"
SECRET_KEY=os.getenv("SECRET_KEY") or ("dev-only-key-not-for-production-use-0000" if DEBUG else None)
ALLOWED_HOSTS=env_list("ALLOWED_HOSTS","localhost,127.0.0.1")
CSRF_TRUSTED_ORIGINS=env_list("CSRF_TRUSTED_ORIGINS")
CORS_ALLOWED_ORIGINS=env_list("CORS_ALLOWED_ORIGINS","http://localhost:3000")
INSTALLED_APPS=[f"django.contrib.{a}" for a in ["admin","auth","contenttypes","sessions","messages","staticfiles"]]+["rest_framework","corsheaders","drf_spectacular","web"]
MIDDLEWARE=["django.middleware.security.SecurityMiddleware","whitenoise.middleware.WhiteNoiseMiddleware","corsheaders.middleware.CorsMiddleware","django.contrib.sessions.middleware.SessionMiddleware","django.middleware.common.CommonMiddleware","django.middleware.csrf.CsrfViewMiddleware","django.contrib.auth.middleware.AuthenticationMiddleware","django.contrib.messages.middleware.MessageMiddleware"]
ROOT_URLCONF="config.urls"
TEMPLATES=[{"BACKEND":"django.template.backends.django.DjangoTemplates","APP_DIRS":True,"OPTIONS":{"context_processors":["django.template.context_processors.request","django.contrib.auth.context_processors.auth","django.contrib.messages.context_processors.messages"]}}]
DATABASES={"default":dj_database_url.parse(os.getenv("DATABASE_URL") or f"sqlite:///{BASE_DIR/'db.sqlite3'}")}
LANGUAGE_CODE="id"
TIME_ZONE="Asia/Jakarta"
USE_TZ=True
STATIC_URL="/static/"
STATIC_ROOT=BASE_DIR/"staticfiles"
MEDIA_URL="/media/"
MEDIA_ROOT=BASE_DIR/"media"
REST_FRAMEWORK={"DEFAULT_AUTHENTICATION_CLASSES":["rest_framework_simplejwt.authentication.JWTAuthentication"],"DEFAULT_SCHEMA_CLASS":"drf_spectacular.openapi.AutoSchema","DEFAULT_THROTTLE_RATES":{"pesan":"5/hour"}}
