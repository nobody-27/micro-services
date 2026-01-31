"""App and Celery config from env."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Flask / uploads
UPLOAD_DIR = os.environ.get("UPLOAD_DIR", os.path.join(BASE_DIR, "whatsapp_bulk/uploads"))
REDIS_URL = os.environ.get("REDIS_URL", "redis://localhost:6379/0")
REDIS_LIST_KEY = os.environ.get("REDIS_LIST_KEY", "uploaded_file_ids")

# RabbitMQ / Celery
RABBITMQ_URL = os.environ.get("RABBITMQ_URL", "amqp://guest:guest@localhost:5672/")
QUEUE_PREFIX = os.environ.get("QUEUE_PREFIX", "k")
FILE_META_QUEUE = os.environ.get("FILE_META_QUEUE", "FILE_META")
FILE_METADATA_QUEUE = os.environ.get("FILE_METADATA_QUEUE", "FILE_METADATA")
BATCH_SIZE = int(os.environ.get("BATCH_SIZE", "100"))
CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL", RABBITMQ_URL)

# Operations API (for campaign → attach-worker)
WHATSAPP_OPERATIONS_API_URL = (os.environ.get("WHATSAPP_OPERATIONS_API_URL") or "http://127.0.0.1:5002").rstrip("/")
CAMPAIGN_WORKER_NAME = os.environ.get("CAMPAIGN_WORKER_NAME", "whatsapp_sender")
