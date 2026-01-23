from pydantic import BaseModel

class MetadataRequest(BaseModel):
    url: str

class ConvertRequest(BaseModel):
    url: str
    format: str

class JobStatusResponse(BaseModel):
    job_id: str
    status: str
    progress: int
    message: str