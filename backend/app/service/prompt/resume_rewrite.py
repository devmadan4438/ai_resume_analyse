def rewrite_resume_prompt(resume_text, job_description):
    return f"""
You are an expert ATS resume optimizer.

TASK:
Rewrite the resume to improve ATS score and match the job description.

RULES:
- Use strong action verbs (Built, Designed, Led, Optimized)
- Add missing relevant keywords from job description
- Improve clarity and impact
- Keep it concise and professional
- Do NOT add fake experience

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_description}

OUTPUT FORMAT:
- Improved Summary
- Improved Experience (bullet points)
- Added Keywords
"""