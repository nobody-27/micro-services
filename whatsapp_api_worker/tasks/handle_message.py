"""whatsapp_api_worker repo: receives message from TESTING_UNIFIED_WHATAPP_BULK; processes body and sends to actual WhatsApp."""
from celery_app import app


@app.task(name="whatsapp_api_worker:handle_message")
def handle_message(message: dict) -> None:
    """Hey am whatsapp_api_worker repo — I'm able to receive the message; I send message to actual WhatsApp like this way."""
    # Read body only and process
    queue_id = message.get("queue_id")
    body_size = message.get("body_size")
    batch_count = message.get("batch_count")
    # TODO: send to actual WhatsApp (e.g. API call per batch / queue_id)
    pass
