"""Celery consumer app: run with `celery -A celery_app worker -l info` (use -l info to avoid DEBUG timer spam) to consume route_bulk_message (and other tasks). Heartbeat so operations_api can check worker is up."""
import os
import sys
import threading
import time
import importlib.util

# Ensure project dir is on path and load config from same dir (works when Celery runs from any cwd)
_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _here)
_spec = importlib.util.spec_from_file_location("config", os.path.join(_here, "config.py"))
_config = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_config)
CELERY_BROKER_URL = _config.CELERY_BROKER_URL
REDIS_URL = _config.REDIS_URL
WORKER_NAME = _config.WORKER_NAME
WORKER_HEARTBEAT_TTL = _config.WORKER_HEARTBEAT_TTL

from celery import Celery
from celery.signals import worker_ready
import redis

# Consumer app; include=["tasks"] registers route_bulk_message etc.
app = Celery("whatsapp_multi_campaign_consumer", broker=CELERY_BROKER_URL, include=["tasks"])
r = redis.from_url(REDIS_URL)
HEARTBEAT_KEY = f"worker_heartbeat:{WORKER_NAME}"


# def _heartbeat_loop():
#     while True:
#         r.setex(HEARTBEAT_KEY, WORKER_HEARTBEAT_TTL, "1")
#         time.sleep(max(1, WORKER_HEARTBEAT_TTL // 2))


# @worker_ready.connect
# def start_heartbeat(sender, **kwargs):
#     t = threading.Thread(target=_heartbeat_loop, daemon=True)
#     t.start()
