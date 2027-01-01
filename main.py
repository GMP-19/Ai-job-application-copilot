from fastapi import FastAPI
from pydantic import BaseModel
from matcher import match_score, missing_keywords

app = FastAPI(title="AI Job Application Copilot")

class MatchRequest(BaseModel):
    cv_text: str
    job_description: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/match")
def match(request: MatchRequest):
    return {
        "match_score": match_score(request.cv_text, request.job_description),
        "missing_keywords": missing_keywords(request.cv_text, request.job_description),
    }