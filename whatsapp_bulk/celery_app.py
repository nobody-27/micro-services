"""
Celery app; tasks in tasks package.

task_routes: By default Celery sends every task to the "celery" queue. Here we
route each task to a named queue so you can:
  - Run one worker for campaign only: celery -A celery_app worker -Q FILE_METADATA
  - Run one worker for process only: celery -A celery_app worker -Q FILE_META
  - Run one worker for both: celery -A celery_app worker -Q FILE_METADATA,FILE_META

You can remove task_routes; then both tasks go to the default "celery" queue and
you run: celery -A celery_app worker -l info (no -Q needed).
"""
from celery import Celery

from config import CELERY_BROKER_URL


app = Celery("whatsapp_bulk", broker=CELERY_BROKER_URL, include=["tasks"])
# task_routes commented: both tasks go to default "celery" queue. Run: celery -A celery_app worker -l info
# app.conf.task_routes = {
#     "tasks.campaign.process_campaign_task": {"queue": FILE_METADATA_QUEUE},
#     "tasks.process.process_file_metadata_task": {"queue": FILE_META_QUEUE},
# }


#explanatioms


# @app.task(name="multi_campaign_consumer:route_bulk_message")
# def route_bulk_message(queue_id: str, message_batch: list[str]) -> None:
#     """Placeholder: actual implementation in another repo."""
#     pass
# @app.task(name="multi_campaign_consumer:process_file_metadata_task")