import spacy
# services/skills.py
def load_skills():
    return [
        # languages
        "python", "java", "javascript", "typescript",

        # backend
        "fastapi", "django", "spring boot", "node.js",

        # frontend
        "react", "next.js", "angular",

        # devops
        "docker", "kubernetes", "aws", "gcp", "azure",

        # databases
        "mysql", "postgresql", "mongodb", "redis",

        # ai/ml
        "machine learning", "deep learning", "nlp",
        "huggingface", "langchain",

        # tools
        "git", "jira", "linux"
    ]

COMMON_SKILLS = load_skills()

nlp = spacy.load("en_core_web_sm")

SKILL_DB = set(load_skills())
def extract_skills(text):
    doc = nlp(text.lower())

    found_skills = set()

    # 1. Direct match
    for token in doc:
        if token.text in SKILL_DB:
            found_skills.add(token.text)

    # 2. Phrase match
    for chunk in doc.noun_chunks:
        if chunk.text in SKILL_DB:
            found_skills.add(chunk.text)

    return list(found_skills)


def skill_gap(resume, job):
    resume_skills = set(extract_skills(resume))
    job_skills = set(extract_skills(job))

    return list(job_skills - resume_skills)

SKILL_SYNONYMS = {
    "react": ["react.js", "reactjs"],
    "node": ["node.js", "nodejs"],
    "ml": ["machine learning"],
    "ai": ["artificial intelligence"]
}

def smart_skill_match(resume_skills, job_skills):
    matched = []

    for js in job_skills:
        for rs in resume_skills:
            if js == rs:
                matched.append(js)
            elif js in SKILL_SYNONYMS and rs in SKILL_SYNONYMS[js]:
                matched.append(js)

    return list(set(matched))

def keyword_density_score(resume_text, job_description):
    jd_words = job_description.lower().split()
    resume_words = resume_text.lower().split()

    count = sum(resume_words.count(word) for word in jd_words)

    return min(count / 50, 1)  # normalize

def section_analysis(text):
    sections = ["experience", "education", "projects", "skills"]
    score = 0

    for sec in sections:
        if sec in text.lower():
            score += 0.25

    return score  # max = 1

def experience_relevance(resume_text, job_description):
    if "years" in resume_text.lower():
        return 0.8
    return 0.4

ACTION_VERBS = ["built", "developed", "led", "designed", "optimized"]

def action_verb_score(text):
    count = sum(text.lower().count(v) for v in ACTION_VERBS)
    return min(count / 10, 1)