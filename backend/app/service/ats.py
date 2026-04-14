# services/ats.py

def keyword_match(resume, job):
    resume_words = set(resume.lower().split())
    job_words = set(job.lower().split())

    match = resume_words.intersection(job_words)
    return len(match) / len(job_words) if job_words else 0


def resume_quality_score(resume):
    score = 0
    text = resume.lower()

    if "experience" in text:
        score += 0.25
    if "skills" in text:
        score += 0.25
    if "education" in text:
        score += 0.25
    if "project" in text:
        score += 0.25

    return score


def calculate_ats_score(similarity, skill_match, keyword_score, quality_score):

    return round(
        (0.4 * similarity +
         0.3 * skill_match +
         0.2 * keyword_score +
         0.1 * quality_score) * 100,
        2
    )