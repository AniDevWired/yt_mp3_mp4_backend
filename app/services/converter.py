import uuid

from yt_dlp import YoutubeDL

from app.core.config import DOWNLOAD_DIR
from app.core.cookies import get_cookies


def convert_video(url: str, output_format: str, progress_callback=None):
    """Convert a video url to a YouTube url."""
    job_id = str(uuid.uuid4())
    job_dir = DOWNLOAD_DIR / job_id
    job_dir.mkdir(parents=True, exist_ok=True)

    def hook(d):
        if d["status"] == "downloading":
            percent = d.get("_percent_str", "0%").replace("%", "")
            try:
                percent = float(percent)
            except:
                percent = 0.0

            if progress_callback:
                progress_callback(percent, "Downloading")

        elif d["status"] == "finished":
            if progress_callback:
                    progress_callback(90, "Converting")


    cookies = get_cookies()

    headers = {"Cookie": cookies} if cookies else {}

    if output_format == "mp3":
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": str(job_dir/"output.%(ext)s"),
            "progress_hooks": [hook],
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
            "quiet": True,
            "headers": headers,
        }
    elif output_format == "mp4":
        ydl_opts = {
            "format": "bestvideo+bestaudio/best",
            "outtmpl": str(job_dir/"output.%(ext)s"),
            "merge_output_format": "mp4",
            "progress_hooks": [hook],
            "quiet": True,
            "headers": headers,
        }
    else:
        raise ValueError(f"Unknown output format: {output_format}")

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

    if  progress_callback:
        progress_callback(100, "Done")

    return {
        "job_id": job_id,
        "file_path": str(job_dir),
        "message": "Done"
    }