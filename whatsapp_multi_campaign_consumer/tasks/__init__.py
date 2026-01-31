"""
Tasks; imported so worker discovers them.
Task module: tasks/route_bulk_message.py (defines route_bulk_message).
Worker loads this via celery_app.py with include=["tasks"].
"""
from .route_bulk_message import route_bulk_message

__all__ = ["route_bulk_message"]
