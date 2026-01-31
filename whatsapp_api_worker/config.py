"""Config; same broker as whatsapp_multi_campaign_consumer."""
import os

CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL", os.environ.get("RABBITMQ_URL", "amqp://guest:guest@localhost:5672/"))
TESTING_UNIFIED_WHATAPP_BULK = "TESTING_UNIFIED_WHATAPP_BULK"
