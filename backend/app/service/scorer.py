def calculate_match_score(resume: str = "", job: str = ""):
    resume_words = set(resume.lower().split())
    job_words = set(job.lower().split())

    match = resume_words.intersection(job_words)
    score = len(match) / len(job_words) * 100 if job_words else 0

    return round(score, 2)

def skill_gap_analysis(resume: str = "", job: str = ""):
    resume_words = set(resume.lower().split())
    job_words = set(job.lower().split())

    missing = job_words - resume_words

    return list(missing)[:20]