# whatsapp_api_worker

Worker that consumes the `whatsapp_api_worker:handle_message` task from the Celery queue **TESTING_UNIFIED_WHATAPP_BULK** (enqueued by whatsapp_multi_campaign_consumer).

**Same broker** as whatsapp_multi_campaign_consumer.

## Payload

`message` dict: `{"queue_id": str, "body_size": int, "batch_count": int}`.

## Run

```bash
pip install -r requirements.txt
celery -A celery_app worker -Q TESTING_UNIFIED_WHATAPP_BULK -l info
```

## Env

- `CELERY_BROKER_URL` / `RABBITMQ_URL` — same as whatsapp_multi_campaign_consumer
