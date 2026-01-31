"""Campaign: Celery task process_campaign_task (routed to FILE_METADATA queue); parses file, batches → route_bulk_message, then attach-worker."""
import os
import requests

from celery_app import app
from config import UPLOAD_DIR, WHATSAPP_OPERATIONS_API_URL, CAMPAIGN_WORKER_NAME, BATCH_SIZE
from services import parse_phones_from_excel, dedupe_phones
from tasks.process import route_bulk_message


@app.task
def process_campaign_task(campaign_id: str, campaign_start: str = None) -> None:
    """Runs from Celery queue FILE_METADATA. After parsing, batches → route_bulk_message per batch, then attach-worker."""
    do_campaign(campaign_id, campaign_start)


def do_campaign(campaign_id: str, campaign_start: str = None) -> None:
    """Read file by campaign_id, parse, dedupe, batch → route_bulk_message.apply_async per batch (same as process.py), then attach-worker."""
    path = _resolve_file_path(campaign_id)
    phones = parse_phones_from_excel(path)
    deduped = dedupe_phones(phones)
    for i in range(0, len(deduped), BATCH_SIZE):
        batch = deduped[i : i + BATCH_SIZE]
        route_bulk_message.apply_async(args=[campaign_id, batch])

    print(f"Whatsapp Operations API URL: {WHATSAPP_OPERATIONS_API_URL}")
    print(f"Campaign Worker Name: {CAMPAIGN_WORKER_NAME}")
    print(f"Campaign ID: {campaign_id}")

    print(f"Attaching worker to {WHATSAPP_OPERATIONS_API_URL}/attach-worker")
    resp = requests.post(
        f"{WHATSAPP_OPERATIONS_API_URL}/attach-worker",
        json={"worker_name": CAMPAIGN_WORKER_NAME, "campaign_id": campaign_id},
        timeout=10,
    )
    print(resp.json())

    resp.raise_for_status()


def _resolve_file_path(campaign_id: str) -> str:
    for ext in (".xlsx", ".xls"):
        path = os.path.join(UPLOAD_DIR, f"{campaign_id}{ext}")
        if os.path.isfile(path):
            return path
    raise FileNotFoundError(f"No file for campaign_id={campaign_id}")
