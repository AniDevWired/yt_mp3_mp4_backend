from fastapi import FastAPI
from app.api.routes import router
from app.workers.worker import worker_loop
from contextlib import asynccontextmanager
import threading

@asynccontextmanager
async def lifespan(app: FastAPI):
    # start the worker in a background thread
    thread = threading.Thread(target=worker_loop, daemon=True)
    thread.start()

    print("Worker started via lifespan")

    yield
    print("Worker stopped via lifespan")

# pass lifespan to fastapi
app = FastAPI(title="YT Converter Backend", lifespan=lifespan)

@app.get("/")
def health():
    return {"status": "ok", "service": "YT Converter Backend"}

app.include_router(router)