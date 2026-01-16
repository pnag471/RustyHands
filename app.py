from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from omr_processor import extract_notes_from_file
import shutil
import os

app = FastAPI()  # 👈 This line defines the "app" FastAPI expects

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/analyze")
async def analyze_sheet(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    notes = extract_notes_from_file(file_path)
    return JSONResponse({"notes": notes})
