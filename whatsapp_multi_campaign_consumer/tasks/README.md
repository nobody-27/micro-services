# Tasks

**Task file:** `route_bulk_message.py` — defines `route_bulk_message` (task name `multi_campaign_consumer:route_bulk_message`).

**How the worker loads it:** `celery_app.py` uses `include=["tasks"]`, so importing the `tasks` package loads this module and registers the task.

**Run worker:** `celery -A celery_app worker -l info -n whatsapp_multi_campaign_consumer@%h --pool=solo` (from repo root).
