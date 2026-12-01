"""FastAPI HTTP adapter for the existing Python AI modules."""
import base64
import os
import tempfile
from pathlib import Path
import cv2
import numpy as np
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from face_detector import detect_faces
from speech_recognizer import transcribe

app = FastAPI(title="Multimodal AI Lab")
app.add_middleware(CORSMiddleware, allow_origins=[
    "https://wondrous-platypus-629595.netlify.app"
], allow_methods=["GET", "POST"], allow_headers=["Content-Type"])

@app.get("/api/health")
def health():
    return {"ok": True}

def read_limited(file, limit):
    data = file.file.read(limit + 1)
    if len(data) > limit:
        raise HTTPException(413, "Capture too large")
    if not data:
        raise HTTPException(400, "Empty capture")
    return data

@app.post("/api/face")
def face(file: UploadFile = File(...)):
    raw = read_limited(file, 2_000_000)
    image = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR)
    if image is None or image.shape[0] * image.shape[1] > 4_000_000:
        raise HTTPException(400, "Invalid or oversized image")
    output, status = detect_faces(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    ok, encoded = cv2.imencode(".jpg", cv2.cvtColor(output, cv2.COLOR_RGB2BGR))
    if not ok:
        raise HTTPException(500, "Image encoding failed")
    return {"image": base64.b64encode(encoded).decode("ascii"), "status": status}

@app.post("/api/speech")
def speech(file: UploadFile = File(...)):
    raw = read_limited(file, 4_000_000)
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "recording.wav"
        path.write_bytes(raw)
        text, status = transcribe(str(path))
    return {"text": text, "status": status}

app.mount("/", StaticFiles(directory=Path(__file__).parent / "frontend", html=True), name="frontend")
