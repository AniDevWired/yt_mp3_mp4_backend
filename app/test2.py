from app.core.queue_system import job_queue, jobs
from app.workers.worker import worker_loop
import threading
import uuid

job_id = str(uuid.uuid4())

jobs[job_id] = {
    "job_id": job_id,
    "url": "https://youtu.be/SWATpeuKlng?si=mRCzMPK6_JPUta-G",
    "format": "mp3",
    "status": "queued",
    "progress": 0,
    "message": "Waiting"
}

job_queue.put(job_id)

threading.Thread(target=worker_loop, daemon=True).start()

while jobs[job_id]["status"] not in ("done", "failed"):
    print(jobs[job_id])
