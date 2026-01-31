"""Config from env."""
import os

REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
PORT = int(os.environ.get("PORT", 5002))
RABBITMQ_URL = os.environ.get("RABBITMQ_URL", "amqp://guest:guest@localhost:5672/")
CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL", RABBITMQ_URL)
WORKER_HEARTBEAT_TTL = int(os.environ.get("WORKER_HEARTBEAT_TTL", 30))
QUEUE_PREFIX = os.environ.get("QUEUE_PREFIX", "TESTING_CODE_PART")
WORKER_NAME = os.environ.get("WORKER_NAME", "whatsapp_sender")
HEARTBEAT_KEY_PREFIX = "worker_heartbeat:"
QUEUES_KEY_PREFIX = "worker_queues:"
# Worker names we check for resume (destination filter); comma-separated in env
DESTINATION_WORKER_NAMES = [
    n.strip() for n in os.environ.get("DESTINATION_WORKER_NAMES", "whatsapp_multi_campaign_consumer").split(",") if n.strip()
]
# Celery worker hostnames for add_consumer (e.g. celery@hostname); comma-separated in env
CELERY_WORKER_DESTINATIONS = [
    n.strip() for n in os.environ.get("CELERY_WORKER_DESTINATIONS", "").split(",") if n.strip()
]
