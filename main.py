from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import anthropic
import os

app = FastAPI(title="CodeMentor-AI", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

class ReviewRequest(BaseModel):
    code: str
    language: str = "auto-detect"

class GenerateRequest(BaseModel):
    prompt: str
    language: str = "Python"

REVIEW_SYSTEM = """You are CodeMentor-AI, an expert code reviewer and mentor. 
When reviewing code, provide structured feedback in this exact JSON format:
{
  "summary": "Brief overall assessment",
  "score": <integer 1-10>,
  "issues": [
    {"severity": "high|medium|low", "title": "Issue title", "description": "Details", "line": "line reference or null"}
  ],
  "improvements": [
    {"title": "Improvement title", "description": "How to improve", "example": "code snippet or null"}
  ],
  "positives": ["List of good things about the code"],
  "refactored": "Optional improved version of the code"
}
Respond ONLY with valid JSON, no markdown, no extra text."""

GENERATE_SYSTEM = """You are CodeMentor-AI, an expert programmer and code generator.
When generating code, provide output in this exact JSON format:
{
  "code": "The complete generated code",
  "language": "The programming language used",
  "explanation": "Step-by-step explanation of how the code works",
  "usage": "How to use/run the code",
  "dependencies": ["list", "of", "dependencies"] 
}
Respond ONLY with valid JSON, no markdown, no extra text."""

@app.get("/", response_class=HTMLResponse)
async def root():
    with open("templates/index.html", "r") as f:
        return f.read()

@app.post("/api/review")
async def review_code(request: ReviewRequest):
    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            system=REVIEW_SYSTEM,
            messages=[{
                "role": "user",
                "content": f"Review this {request.language} code:\n\n```\n{request.code}\n```"
            }]
        )
        import json
        result = json.loads(message.content[0].text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/generate")
async def generate_code(request: GenerateRequest):
    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4096,
            system=GENERATE_SYSTEM,
            messages=[{
                "role": "user",
                "content": f"Generate {request.language} code for: {request.prompt}"
            }]
        )
        import json
        result = json.loads(message.content[0].text)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "CodeMentor-AI"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)