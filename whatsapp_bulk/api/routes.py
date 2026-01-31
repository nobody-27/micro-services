"""Flask routes: upload-excel, campaign, process."""
import os
import uuid
from flask import Blueprint, request, jsonify
import redis

from config import UPLOAD_DIR, REDIS_URL, REDIS_LIST_KEY, FILE_METADATA_QUEUE
from services import parse_phones_from_excel
from tasks import process_campaign_task, process_file_metadata_task

bp = Blueprint("api", __name__)
r = redis.from_url(REDIS_URL)


@bp.route("/upload-excel", methods=["POST"])
def upload_excel():
    if "file" not in request.files:
        return jsonify({"error": "No file"}), 400
    f = request.files["file"]
    if not f or not f.filename or not f.filename.lower().endswith((".xlsx", ".xls")):
        return jsonify({"error": "Invalid or missing Excel file"}), 400

    file_id = str(uuid.uuid4())
    ext = ".xlsx" if f.filename.lower().endswith(".xlsx") else ".xls"
    path = os.path.join(UPLOAD_DIR, f"{file_id}{ext}")
    f.save(path)

    username = request.form.get("username", "")
    if username:
        r.lpush(f"user:{username}:files", file_id)
    r.lpush(REDIS_LIST_KEY, file_id)

    return jsonify({"file_id": file_id, "filename": f"{file_id}{ext}"})


@bp.route("/campaign", methods=["POST"])
def campaign():
    """Enqueue Celery task to FILE_METADATA queue; task parses file, pushes to dynamic queue campaign_id."""
    body = request.get_json(force=True, silent=True) or {}
    campaign_id = body.get("campaign_id") or request.form.get("campaign_id")
    campaign_start = body.get("campaign_start") or request.form.get("campaign_start")
    if not campaign_id:
        return jsonify({"error": "campaign_id required"}), 400
    process_campaign_task.apply_async(
        kwargs={"campaign_id": campaign_id, "campaign_start": campaign_start},
        queue=FILE_METADATA_QUEUE,
    )
    return jsonify({"campaign_id": campaign_id, "status": "queued"})


@bp.route("/process", methods=["POST"])
def process():
    body = request.get_json(force=True, silent=True) or {}
    unique_id = body.get("unique_id") or request.form.get("unique_id")
    if not unique_id:
        return jsonify({"error": "unique_id required"}), 400

    path = _resolve_file_path(unique_id)
    if path is None:
        return jsonify({"error": "File not found for this unique_id"}), 404

    phones = parse_phones_from_excel(path)
    queue_id = str(uuid.uuid4())
    process_file_metadata_task.delay(queue_id=queue_id, phones=phones)

    return jsonify({"unique_id": unique_id, "queue_id": queue_id, "phone_count": len(phones)})


def _resolve_file_path(unique_id: str) -> str | None:
    for ext in (".xlsx", ".xls"):
        p = os.path.join(UPLOAD_DIR, f"{unique_id}{ext}")
        if os.path.isfile(p):
            return p
    return None
