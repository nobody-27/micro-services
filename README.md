# Testing – WhatsApp bulk flow

**Prereqs:** Docker (for Redis + RabbitMQ) or local Redis + RabbitMQ.

## 1. Start Redis + RabbitMQ (Docker)

```bash
cd N:\Testing
docker compose up -d
```

- Redis: `localhost:6379`
- RabbitMQ AMQP: `localhost:5672` (guest/guest)
- RabbitMQ Management: http://localhost:15672 (guest/guest)

## 2. Run the apps (from repo root)

Use the same broker/Redis; defaults work with Docker above.

**Terminal 1 – whatsapp_bulk API**
```bash
cd whatsapp_bulk
pip install -r requirements.txt
python app.py
```

**Terminal 2 – whatsapp_bulk Celery worker**
```bash
cd whatsapp_bulk
celery -A celery_app worker -l info
```

**Terminal 3 – whatsapp_multi_campaign_consumer Celery worker**
```bash
cd whatsapp_multi_campaign_consumer
pip install -r requirements.txt
celery -A celery_app worker -l info
```

**Terminal 4 – whatsapp_operations_api**
```bash
cd whatsapp_operations_api
pip install -r requirements.txt
python app.py
```

**Terminal 5 – whatsapp_operations_api worker (attach-worker)**
```bash
cd whatsapp_operations_api
python main.py
```

**Terminal 6 – whatsapp_api_worker (optional, for handle_message)**
```bash
cd whatsapp_api_worker
pip install -r requirements.txt
celery -A celery_app worker -Q TESTING_UNIFIED_WHATAPP_BULK -l info
```

## Env (optional)

Copy `.env.example` to `.env` and set if needed. Defaults assume Docker:

- `REDIS_URL=redis://localhost:6379/0`
- `RABBITMQ_URL=amqp://guest:guest@localhost:5672/`

## Repos

| Repo | Port | Role |
|------|------|------|
| whatsapp_bulk | 5001 | Upload Excel, /campaign, /process → Celery |
| whatsapp_operations_api | 5002 | /attach-worker, /resume, /health |
| whatsapp_multi_campaign_consumer | - | Celery worker: route_bulk_message |
| whatsapp_api_worker | - | Celery worker: handle_message (queue TESTING_UNIFIED_WHATAPP_BULK) |
