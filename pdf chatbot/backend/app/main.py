from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import shutil
import os
from .tasks import process_pdf, query_pdf
from .db import Base, engine

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Send to Celery worker
    task = process_pdf.delay(file_path, file.filename)
    return JSONResponse({"task_id": task.id, "filename": file.filename})

@app.get("/query/")
def query(text: str, k: int = 3):
    task = query_pdf.delay(text, k)
    return JSONResponse({"task_id": task.id})
