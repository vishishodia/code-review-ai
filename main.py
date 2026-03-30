from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from analyzer import analyze_code
from complexity import estimate_complexity
from ai_suggester import get_ai_suggestion

app = FastAPI(title="AI Code Reviewer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class CodeInput(BaseModel):
    code: str

@app.get("/")
def home():
    return {"message": "AI Code Reviewer is running"}

@app.post("/analyze")
def analyze(input: CodeInput):
    analysis = analyze_code(input.code)
    complexity = estimate_complexity(input.code)
    suggestion = get_ai_suggestion(input.code)

    return {
        "analysis": analysis,
        "complexity": complexity,
        "ai_suggestion": suggestion
    }