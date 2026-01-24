import os
import uuid

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import FileResponse

from app.api.schemas import ConvertRequest, JobStatusResponse
from app.core.queue_system import job_queue, jobs
from app.core.cookies import set_cookies, get_cookies

router = APIRouter()

# Convert endpoint --- Enqueue only
@router.post("/convert")
def convert(request: ConvertRequest):
    if request.format not in ["mp3", "mp4"]:
        raise HTTPException(status_code=400, detail="Invalid format")

    job_id = str(uuid.uuid4())

    jobs[job_id] = {
        "job_id": job_id,
        "url": request.url,
        "format": request.format,
        "status": "queued",
        "progress": 0,
        "message": "Waiting in queue",
    }

    job_queue.put(job_id)
    return {"job_id": job_id}

# Status endpoint -- polling
@router.get("/status/{job_id}", response_model=JobStatusResponse)
def status(job_id: str):
    job = jobs.get(job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return job

# Download endpoint
@router.get("/download/{job_id}")
def download(job_id: str):
    job = jobs.get(job_id)

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    if job["status"] != "done":
        raise HTTPException(status_code=400, detail="Job is not ready for download")

    file_path = job.get("file_path")

    if not file_path or not os.path.exists(file_path):
        raise HTTPException(status_code=500, detail="File not found on server")

    filename = os.path.basename(file_path)
    return FileResponse(path=file_path, filename=filename, media_type="application/octet-stream")

# Set cookies
@router.post("/set-cookies")
async def receive_cookies(request: Request):
    data = await request.json()
    cookie_string = data.get("cookies")
    if not cookie_string:
        raise HTTPException(status_code=400, detail="Cookies not set")
    set_cookies(cookie_string)
    return {"status": "ok", "message": "Cookies saved"}

# health point
@router.get("/cookies-status")
def cookies_status():
    cookies = get_cookies()
    return {"present": bool(cookies)}