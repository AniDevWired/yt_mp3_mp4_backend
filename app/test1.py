from app.services.converter import convert_video

def progress(p, msg):
    print(f"{p}% - {msg}")

convert_video(
    "https://youtu.be/QjVjoxr_fH8?si=HcdyS2JezGxf5fRf",
    "mp3",
    progress_callback=progress
)
