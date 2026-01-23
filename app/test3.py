# test3.py
import time
import threading
import uuid
from pathlib import Path

from app.core.queue_system import job_queue, jobs
from app.workers.worker import worker_loop
from app.core.config import DOWNLOAD_DIR

# Make sure downloads folder exists
DOWNLOAD_DIR.mkdir(exist_ok=True)

# Start the existing worker in a background thread
thread = threading.Thread(target=worker_loop, daemon=True)
thread.start()


# Function to enqueue a job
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


# Example URLs: first valid, second one simulates 403/restricted
urls = [
    "https://www.youtube.com/watch?v=SWATpeuKlng",  # valid video
    "https://www.youtube.com/watch?v=RESTRICTED_VIDEO"  # 403/restricted
]

# Enqueue jobs
job_ids = [enqueue_job(url, "mp4") for url in urls]

# Poll jobs and display live progress
def monitor_jobs():
    while any(jobs[j]["status"] not in ["done", "failed"] for j in job_ids):
        print("\n--- Job Status ---")
        for j in job_ids:
            job = jobs[j]
            status_line = f"[{job['job_id'][:8]}] {job['status'].ljust(10)} {job['progress']:3d}% - {job['message']}"
            print(status_line)
        time.sleep(2)  # refresh every 2 seconds

monitor_jobs()

# Final summary
print("\nAll jobs finished. Summary:")
for j in job_ids:
    job = jobs[j]
    print(f"{job['job_id']}: {job['status']} - {job['message']}")
    if job.get("file_path") and Path(job["file_path"]).exists():
        print(f"  Saved at: {job['file_path']}")
    else:
        print("  No file generated.")
