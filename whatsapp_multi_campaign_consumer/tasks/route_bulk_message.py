"""route_bulk_message: compute body size, send handle_message to TESTING_UNIFIED_WHATAPP_BULK (consumed by whatsapp_api_worker)."""
import json

from celery_app import app

TESTING_UNIFIED_WHATAPP_BULK = "TESTING_UNIFIED_WHATAPP_BULK"
HANDLE_MESSAGE_TASK_NAME = "whatsapp_api_worker:handle_message"

@app.task(name="whatsapp_api_worker:handle_message")
def handle_message(message: dict) -> None:
    """Placeholder: consumed by whatsapp_api_worker (queue TESTING_UNIFIED_WHATAPP_BULK); implement elsewhere."""
    pass

@app.task(name="multi_campaign_consumer:route_bulk_message")
def route_bulk_message(queue_id: str, message_batch: list[str]) -> None:
    """Compute body size; send to whatsapp_api_worker via send_task."""
    if not message_batch:
        return
    body_size = len(json.dumps(message_batch).encode("utf-8"))
    payload = {"queue_id": queue_id, "body_size": body_size, "batch_count": len(message_batch)}
    handle_message.apply_async(args=[payload], queue=TESTING_UNIFIED_WHATAPP_BULK)
