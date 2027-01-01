# Ai-job-application-copilot
AI-powered job application copilot that matches CVs to job descriptions, finds skill gaps, and generates tailored cover letters using LLM, RAG and FastAPI.
 ##Features
 •  CV and job description matching
 •  Skill gap detection
 •  Tailored cover letter generation  
Tech Stack
 •  Python, FastAPI
 •  LLM, RAG  
Example request
POST /match with JSON body:
{"cv_text": "Python FastAPI", "job_description": "Python FastAPI Docker"}

Example response:
{"match_score": 67, "missing_keywords": ["docker"]}  
  
Current status
 •  Health endpoint working
 •  Keyword match score working
 •  Missing skills list working
 •  Next: tailored cover letter