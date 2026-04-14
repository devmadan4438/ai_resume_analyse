from fastapi import UploadFile
import fitz  # PyMuPDF
from docx import Document

async def extract_text(file: UploadFile):
    content  = await file.read()

    if file.filename.endswith(".pdf"):
        doc = fitz.open(stream=content, filetype="pdf")
        return " ".join([page.get_text() for page in doc])
    elif file.filename.endswith(".docx"):
        doc = Document(file.file)
        return "\n".join([para.text for para in doc.paragraphs])
    return ""
