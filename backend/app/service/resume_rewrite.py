from transformers import pipeline
from app.service.prompt.resume_rewrite import rewrite_resume_prompt
rewriter = pipeline("text-generation", model="google/flan-t5-large")

def rewrite_resume(resume_text, job_description):
    prompt = rewrite_resume_prompt(resume_text, job_description)

    result = rewriter(prompt, max_length=512)

    return result[0]["generated_text"]