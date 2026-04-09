# worker/celery_worker.py
from celery import Celery
from scanner.main import run_scan  # your Phase 1 function
from models import Scan
from database import SessionLocal

celery_app = Celery(
    "vulnscan",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0"
)

@celery_app.task
def scan_task(url):
    result = run_scan(url)

    db = SessionLocal()
    scan = Scan(url=url, result=result)
    db.add(scan)
    db.commit()

    return result