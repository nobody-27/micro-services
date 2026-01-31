"""Config from env; same broker as whatsapp_bulk so this worker consumes route_bulk_message tasks."""
import os

CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL", os.environ.get("RABBITMQ_URL", "amqp://guest:guest@localhost:5672/"))
RABBITMQ_URL = os.environ.get("RABBITMQ_URL", "amqp://guest:guest@localhost:5672/")
QUEUE_PREFIX = os.environ.get("QUEUE_PREFIX", "k")
REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
# Name used for heartbeat; operations_api checks this name (destination) for start_campaign / resume_campaign
WORKER_NAME = os.environ.get("WORKER_NAME", "whatsapp_multi_campaign_consumer")
WORKER_HEARTBEAT_TTL = int(os.environ.get("WORKER_HEARTBEAT_TTL", 30))
