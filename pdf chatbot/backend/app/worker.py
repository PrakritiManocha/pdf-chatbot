from celery import Celery
from .celeryconfig import broker_url, result_backend

celery_app = Celery('worker', broker=broker_url, backend=result_backend)
celery_app.config_from_object('backend.celeryconfig')
