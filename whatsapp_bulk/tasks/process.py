"""Process task: dedupe, batch phones, then apply_async route_bulk_message per batch."""
from celery_app import app
from config import BATCH_SIZE
from services import dedupe_phones


@app.task(name="multi_campaign_consumer:route_bulk_message")
def route_bulk_message(queue_id: str, message_batch: list[str]) -> None:
    """Placeholder: actual implementation in another repo."""
    pass


@app.task(name="multi_campaign_consumer:process_file_metadata_task")
def process_file_metadata_task(queue_id: str, phones: list[str]) -> None:
    """Dedupe phones, split into batches, enqueue route_bulk_message per batch."""
    deduped = dedupe_phones(phones)
    for i in range(0, len(deduped), BATCH_SIZE):
        batch = deduped[i : i + BATCH_SIZE]
        route_bulk_message.apply_async(args=[queue_id, batch])
