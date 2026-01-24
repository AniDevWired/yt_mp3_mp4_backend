import threading
import time
import uuid
from pathlib import Path

from app.core.config import DOWNLOAD_DIR
from app.core.cookies import set_cookies, get_cookies
from app.core.queue_system import job_queue, jobs
from app.workers.worker import worker_loop

# Make sure download folder exists
DOWNLOAD_DIR.mkdir(exist_ok=True)

# Start worker thread
thread = threading.Thread(target=worker_loop, daemon=True)
thread.start()
print("Worker started in test script")

# --- Step 1: Set cookies (simulate Flutter POST) ---
# Replace this string with a real YouTube cookie string from your Flutter WebView
fake_cookie_string = "SID=g.a0005wg2Ep14adlKEdg9clEEGcg-ZkSHmnn7XM9lYZUmIbbw7OggosPJuL0EzUSorG6e1UCyoQACgYKARUSARISFQHGX2MiLU0WjzV_wJrRDvAX0AmzYxoVAUF8yKp75va-Yu3QYKWFilkC7iPf0076; HSID=A3MQqeA9emHP6KFIA; SSID=ANarPJg1W9V51hrAM"
set_cookies(fake_cookie_string)
print("Cookies set for backend:", get_cookies())

# --- Step 2: Enqueue a job ---
def enqueue_job(url, fmt):
    job_id = str(uuid.uuid4())
    jobs[job_id] = {
        "job_id": job_id,
        "url": url,
        "format": fmt,
        "status": "queued",
        "progress": 0,
        "message": "Waiting in queue",
    }
    job_queue.put(job_id)
    return job_id

video_url = "https://www.youtube.com/watch?v=SWATpeuKlng"  # replace with restricted video if you want
job_id = enqueue_job(video_url, "mp3")
print("Job enqueued with ID:", job_id)

# --- Step 3: Poll job status ---
def monitor_job(job_id):
    while jobs[job_id]["status"] not in ["done", "failed"]:
        job = jobs[job_id]
        print(
            f"[{job_id[:8]}] {job['status'].ljust(12)} {job['progress']:3d}% - {job['message']}"
        )
        time.sleep(2)
    job = jobs[job_id]
    print(f"Final status: {job['status']} - {job['message']}")
    if Path(job.get("file_path", "")).exists():
        print("File saved at:", job["file_path"])
    else:
        print("No file generated.")

monitor_job(job_id)
