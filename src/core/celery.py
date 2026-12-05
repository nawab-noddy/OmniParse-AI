from celery import Celery
from src.core.config import settings

celery_app = Celery(
    "omniparse_ai",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=["src.tasks.document_tasks"]
)

celery_app.conf.update(
    task_serializer = "json",
    result_serializer = "json",
    accpet_content = ["json"],
    timezone = "UTC",
    enable_utc=True,
    task_ack_late=True,
    task_reject_on_worker_lost=True,
)