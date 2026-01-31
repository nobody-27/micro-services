"""Celery app; worker consumes from queue TESTING_UNIFIED_WHATAPP_BULK."""
from celery import Celery

from config import CELERY_BROKER_URL

app = Celery("whatsapp_api_worker", broker=CELERY_BROKER_URL, include=["tasks"])
