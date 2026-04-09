from requests.sessions import Request

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Scan
from worker.celery_worker import scan_task
from celery.result import AsyncResult
from fastapi.responses import FileResponse
from utils.pdf_generator import generate_pdf
from slowapi import Limiter
from slowapi.util import get_remote_address


# ✅ FIRST create app
app = FastAPI()

# ✅ THEN add middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------
# Routes
# ------------------------

limiter = Limiter(key_func=get_remote_address)

@app.post("/scan")
@limiter.limit("5/minute")
def start_scan(request: Request, url: str):
    task = scan_task.delay(url)
    return {"task_id": task.id}

@app.get("/scan/{task_id}")
def get_status(task_id: str):
    task = AsyncResult(task_id)
    return {
        "status": task.status,
        "result": task.result if task.ready() else None
    }

@app.get("/scan/{task_id}/download")
def download_report(task_id: str):
    task = AsyncResult(task_id)

    if not task.ready():
        return {"error": "Scan not completed"}

    file_path = generate_pdf(task.result)
    return FileResponse(file_path, filename="scan_report.pdf")

@app.get("/history")
def get_history():
    db = SessionLocal()
    scans = db.query(Scan).all()

    return scans