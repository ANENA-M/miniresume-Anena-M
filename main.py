from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()


candidates = []


class Candidate(BaseModel):
    full_name: str
    dob: str
    contact_number: str
    address: str
    education: str
    experience: float
    technology: str



@app.get("/health")
def health_check():
    return {"status": "OK"}



@app.post("/candidate")
def add_candidate(candidate: Candidate):
    candidates.append(candidate)
    return {"message": "Candidate added successfully"}



@app.get("/candidates")
def get_candidates():
    return candidates



@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):

    allowed_types = [
        "application/pdf",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ]

    if file.content_type not in allowed_types:
        raise HTTPException(status_code=400, detail="Invalid file type")

    return {
        "filename": file.filename,
        "message": "Resume uploaded successfully"
    }
