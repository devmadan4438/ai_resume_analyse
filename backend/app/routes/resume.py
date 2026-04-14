# routes/resume.py
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.service.parser import extract_text
from app.service.analyser import analyze_resumeV2, analyze_resume, analyze_resume_advanced

router = APIRouter()

@router.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):
    try:
        # Validate file
        if not file.filename:
            raise HTTPException(status_code=400, detail="File is required")

        # Extract text
        text = await extract_text(file)

        if not text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text")

        # Analyze (AI)
        result = analyze_resume_advanced(text, job_description)

        return {
            "status": "success",
            "data": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))