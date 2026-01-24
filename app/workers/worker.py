import time
from app.core.queue_system import job_queue, jobs
from app.services.converter import convert_video
from yt_dlp.utils import DownloadError

def worker_loop():
    print("Worker started. Waiting for jobs...")

    while True:
        job_id = job_queue.get()
        job = jobs.get(job_id)

        if not job:
            continue

        try:
            job["status"] = "downloading"
            job["progress"] = 0
            job["message"] = "Starting download"

            def progress_callback(percent, message):
                if message == "Converting":
                    job["status"] = "converting"
                job["progress"] = int(percent)
                job["message"] = message

            result = convert_video(
                url=job["url"],
                output_format=job["format"],
                progress_callback=progress_callback
            )

            job["status"] = "done"
            job["progress"] = 100
            job["file_path"] = result["file_path"]
            job["message"] = "Conversion completed successfully"

        except DownloadError as e:
            if "HTTP Error 403" in str(e) or "sign in to confirm" in str(e).lower():
                job["status"] = "failed"
                job["message"] = "Video cannot be downloaded due to restricted permissions. Cookies may be invalid."
                from app.core.cookies import clear_cookies
                clear_cookies()
            else:
                job["status"] = "failed"
                job["message"] = f"Download error: {str(e)}"

        except Exception as e:
            job["status"] = "failed"
            job["message"] = str(e)

        finally:
            job_queue.task_done()
            time.sleep(1)