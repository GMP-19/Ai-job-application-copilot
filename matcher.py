import re

STOP_WORDS = {"with", "and", "the", "for", "you", "your", "will", "this", "that", "from", "have", "are"}

def extract_keywords(text):
    words = re.findall(r"[a-zA-Z+#]+", text.lower())
    return {word for word in words if len(word) > 3 and word not in STOP_WORDS}

def match_score(cv_text, job_description):
    job_keywords = extract_keywords(job_description)
    if not job_keywords:
        return 0
    matched = job_keywords & extract_keywords(cv_text)
    return round(len(matched) / len(job_keywords) * 100)

def missing_keywords(cv_text, job_description):
    return sorted(extract_keywords(job_description) - extract_keywords(cv_text))