# services/embedding.py

from sentence_transformers import SentenceTransformer, util

# Load once (VERY IMPORTANT)
model = SentenceTransformer("all-MiniLM-L6-v2")

def get_similarity(resume_text: str, job_text: str):
    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    job_embedding = model.encode(job_text, convert_to_tensor=True)

    score = util.cos_sim(resume_embedding, job_embedding)

    return float(score[0][0])
