# services/analyzer.py
from transformers import pipeline
from app.service.scorer import calculate_match_score, skill_gap_analysis
from app.service.skills import skill_gap, extract_skills, keyword_density_score, smart_skill_match, keyword_density_score, section_analysis, experience_relevance, action_verb_score
from app.service.embedding import get_similarity
from app.service.summarizer import summarize_text
from app.service.ats import keyword_match, resume_quality_score, calculate_ats_score
# from app.service.resume_rewrite import rewrite_resume

# Load once (IMPORTANT)
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def analyze_resume(resume_text: str= '', job_description: str= ''):

    # 1. Summary
    summary = summarizer(resume_text[:1000], max_length=130, min_length=30)[0]['summary_text']

    # 2. Match Score
    score = calculate_match_score(resume_text, job_description)

    # 3. Skill Gap
    gaps = skill_gap_analysis(resume_text, job_description)

    return {
        "summary": summary,
        "match_score": score,
        "skill_gaps": gaps
    }

def analyze_resumeV2(resume_text, job_description):

    summary = summarize_text(resume_text)

    similarity = get_similarity(resume_text, job_description)

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    skill_match = len(set(resume_skills) & set(job_skills)) / len(job_skills) if job_skills else 0

    keyword_score = keyword_match(resume_text, job_description)

    quality_score = resume_quality_score(resume_text)

    ats_score = calculate_ats_score(
        similarity,
        skill_match,
        keyword_score,
        quality_score
    )

    return {
        "summary": summary,
        "match_score": round(similarity * 100, 2),
        "ats_score": ats_score,
        "skill_gaps": list(set(job_skills) - set(resume_skills))
    }

def analyze_resume_advanced(resume_text, job_description):

    # ---------------------------
    # 1. SUMMARY
    # ---------------------------
    summary = summarize_text(resume_text)

    # ---------------------------
    # 2. SEMANTIC SIMILARITY (BERT/Embedding)
    # ---------------------------
    similarity = get_similarity(resume_text, job_description)  # 0–1

    # ---------------------------
    # 3. SKILL MATCH (SMART MATCH)
    # ---------------------------
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched_skills = smart_skill_match(resume_skills, job_skills)

    skill_match = len(matched_skills) / len(job_skills) if job_skills else 0

    # ---------------------------
    # 4. KEYWORD DENSITY
    # ---------------------------
    keyword_score = keyword_density_score(resume_text, job_description)

    # ---------------------------
    # 5. SECTION DETECTION
    # ---------------------------
    section_score = section_analysis(resume_text)

    # ---------------------------
    # 6. EXPERIENCE RELEVANCE
    # ---------------------------
    experience_score = experience_relevance(resume_text, job_description)

    # ---------------------------
    # 7. QUALITY SCORE
    # ---------------------------
    quality_score = resume_quality_score(resume_text)

    # ---------------------------
    # FINAL ATS SCORE
    # ---------------------------
    ats_score = round((
        0.30 * similarity +
        0.25 * skill_match +
        0.15 * keyword_score +
        0.10 * section_score +
        0.10 * experience_score +
        0.10 * quality_score
    ) * 100, 2)

    # improved_resume = rewrite_resume(resume_text, job_description)

    return {
        "summary": summary,
        "match_score": round(similarity * 100, 2),
        "ats_score": ats_score,
        "matched_skills": matched_skills,
        "missing_skills": list(set(job_skills) - set(matched_skills)),
        "section_score": section_score,
        "keyword_score": keyword_score,
        "experience_score": experience_score,
        "improved_resume": improved_resume
    }