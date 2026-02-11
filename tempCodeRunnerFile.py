from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pytesseract
from PIL import Image
import cv2
import numpy as np
import os
import uuid

# ✅ Tesseract path (VERY IMPORTANT)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

DOCUMENT_MEMORY = []

@app.get("/")
def home():
    return {"message": "DOCAI FREE MODE is running 🧠"}

# ---------------- OCR + FACE LOGIC ----------------

def analyze_image(image_path):
    img = Image.open(image_path)

    # OCR
    text = pytesseract.image_to_string(img).strip()

    # OpenCV face detection
    cv_img = cv2.imread(image_path)
    gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    # Decide type
    if len(text) > 20:
        doc_type = "Document"
    elif len(faces) > 0:
        doc_type = "Selfie / Face Photo"
    else:
        doc_type = "Normal Photo"

    return {
        "text": text,
        "faces_detected": len(faces),
        "type": doc_type
    }

# ---------------- Upload ----------------

@app.post("/upload-document")
async def upload_document(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")

    with open(file_path, "wb") as f:
        f.write(await file.read())

    try:
        result = analyze_image(file_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    DOCUMENT_MEMORY.append({
        "file": file.filename,
        "path": file_path,
        "analysis": result
    })

    return {
        "message": "File processed successfully ✅",
        "analysis": result
    }

# ---------------- Search ----------------

@app.post("/find-document")
def find_document(query: dict):
    q = query.get("query", "").lower()

    if not q:
        return {"answer": "Kuch to pucho 🙂"}

    for doc in DOCUMENT_MEMORY:
        if q in doc["analysis"]["text"].lower():
            return {
                "found": True,
                "file": doc["file"],
                "type": doc["analysis"]["type"],
                "text": doc["analysis"]["text"][:300]
            }

    return {"found": False, "answer": "Matching document nahi mila"}
