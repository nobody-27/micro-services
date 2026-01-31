# whatsapp_bulk

Upload Excel, run campaigns (parse → queue + attach-worker), or process by unique_id (parse → queue).

## Structure

```
whatsapp_bulk/
  app.py           # Flask app, register blueprint
  run.py           # python run.py
  config.py        # env-based config
  celery_app.py    # Celery app (broker from config)
  requirements.txt
  api/
    routes.py      # /upload-excel, /campaign, /process
  services/
    excel.py       # parse_phones_from_excel, dedupe_phones
  tasks/
    campaign.py    # process_campaign_task
    process.py     # process_file_metadata_task
  uploads/         # created at runtime
```

## Run

From project root (`whatsapp_bulk/`):

```bash
pip install -r requirements.txt

# Flask API
python app.py
# or
python run.py

# Celery worker (FILE_METADATA + FILE_META)
celery -A celery_app worker -l info -Q FILE_METADATA,FILE_META
```

## Env

See `config.py`: `UPLOAD_DIR`, `REDIS_URL`, `RABBITMQ_URL`, `CELERY_BROKER_URL`, `FILE_METADATA_QUEUE`, `FILE_META_QUEUE`, `BATCH_SIZE`, `WHATSAPP_OPERATIONS_API_URL`, `CAMPAIGN_WORKER_NAME`.
