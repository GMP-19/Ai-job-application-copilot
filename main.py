from fastapi import FastAPI

app = FastAPI(title="AI Job Application Copilot")

@app.get("/health")
def health():
    return {"status": "ok"}
