"""whatsapp_operations_api: attach-worker (Celery add_consumer + Redis), resume (check active workers filtered by destination)."""
import os
from flask import Flask, request, jsonify
import redis
from celery import Celery

from config import (
    REDIS_URL,
    HEARTBEAT_KEY_PREFIX,
    QUEUE_PREFIX,
    QUEUES_KEY_PREFIX,
    DESTINATION_WORKER_NAMES,
    CELERY_BROKER_URL,
    CELERY_WORKER_DESTINATIONS,
)

app = Flask(__name__)
r = redis.from_url(REDIS_URL)
# Celery app (same broker) for control.add_consumer
celery_app = Celery("whatsapp_operations_api", broker=CELERY_BROKER_URL)



def get_active_workers() -> set[str]:
    """Return all active Celery workers as a set of worker names."""
    insp = celery_app.control.inspect()
    ping = insp.ping() or {}
    return set(ping.keys())


def get_active_workers_filtered_by_prefix(prefix: str = "whatsapp_multi_campaign_consumer") -> list[str]:
    """Return active workers whose names start with the given prefix using lambda."""
    active_workers = get_active_workers()
    return list(filter(lambda w: w.startswith(prefix), active_workers))

@app.route("/attach-worker", methods=["POST"])
def attach_worker():
    """
    Attach a worker to a queue (points that worker at queue_name).
    1. Check worker is running (heartbeat in Redis).
    2. Add queue_name = prefix+campaign_id to Redis set worker_queues:{worker_name}.
    3. Publish to Redis channel "worker_queues" so the running worker subscribes and starts consuming from that RabbitMQ queue.
    Worker must be running (e.g. python main.py) and heartbeating with the same worker_name.
    """
    body = request.get_json(force=True, silent=True) or {}
    worker_name = body.get("worker_name")
    campaign_id = body.get("campaign_id")
    if not worker_name or not campaign_id:
        return jsonify({"error": "worker_name and campaign_id required"}), 400

    active_workers = get_active_workers_filtered_by_prefix()
    print(f"Active workers: {active_workers}")

    if not active_workers:
        return jsonify({"error": f"Worker '{worker_name}' is not running", "attached": False}), 503

    queue_name = (QUEUE_PREFIX or "") + campaign_id
    print(f"Queue name: {queue_name}")

    try:
        celery_app.control.add_consumer(queue_name, reply=True, destination=active_workers)
        print(f"Added consumer to {active_workers}")
    except Exception as e:
        return jsonify({"error": f"Error adding consumer: {e}", "attached": False}), 500

    return jsonify({"attached": True, "worker_name": worker_name, "campaign_id": campaign_id, "queue_name": queue_name})


@app.route("/resume", methods=["POST", "GET"])
def resume():
    """
    Check how many workers are active; filter by destination.
    If none active -> error. If active -> return count and list of active workers (filtered by destination).
    """
    active = get_active_workers_filtered_by_prefix()()
    count = len(active)

    if count == 0:
        return jsonify({
            "ok": False,
            "error": "Workers are not up",
            "message": "No active workers for destination. Task needs to be manually run (in dynamic queue).",
            "destination": DESTINATION_WORKER_NAMES,
            "active_count": 0,
            "active_workers": [],
        }), 503

    return jsonify({
        "ok": True,
        "active_count": count,
        "active_workers": active,
        "destination": DESTINATION_WORKER_NAMES,
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


