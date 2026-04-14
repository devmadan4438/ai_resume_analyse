from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import resume
import os
from dotenv import load_dotenv
import uvicorn

load_dotenv()

PORT = int(os.getenv("PORT", 5000))

app = FastAPI(title="Resume Analyser")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(resume.router)


@app.get("/")
def root():
    return {"message": "AI Resume Analyser Running"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=PORT, reload=True)