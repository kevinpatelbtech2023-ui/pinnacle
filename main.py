from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
import json
from services import parser, gpt  # added gemini import

app = FastAPI()

# Allow frontend requests (change origins later for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure uploads folder exists
os.makedirs("uploads", exist_ok=True)

@app.post("/upload_resume")
async def upload_resume(file: UploadFile = File(...)):
    file_location = f"uploads/{file.filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())

    extracted_text = parser.extract_text(file_location)

    return {
        "filename": file.filename,
        "parsed_text": extracted_text[:500]  # preview first 500 chars
    }

@app.post("/generate_questions")  # <-- new endpoint added here
async def generate_questions(file: UploadFile = File(...)):
    upload_dir = "uploads"
    file_location = os.path.join(upload_dir, file.filename)

    try:
        contents = await file.read()
        with open(file_location, "wb") as f:
            f.write(contents)

        resume_text = parser.extract_text(file_location)

        questions_json = gpt.generate_questions(resume_text)

        questions = json.loads(questions_json) if isinstance(questions_json, str) else questions_json

        return {
            "filename": file.filename,
            "questions": questions
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing file: {e}")

@app.get("/")
def root():
    return {"message": "Backend is running"}


