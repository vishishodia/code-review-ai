# ⚡ AI Code Review & Optimization Engine

A system that analyzes code for inefficiencies, estimates time complexity, and suggests optimizations using a locally-hosted LLM (LLaMA 3).

## Features
- Detects loops, recursion, and inefficient patterns
- Estimates time complexity (O(1) to O(n³))
- AI-powered suggestions via LLaMA 3 (Ollama)
- Clean web UI for interactive analysis
- Fully containerized with Docker

## Tech Stack
- Python, FastAPI, Ollama (LLaMA 3), Docker

## Setup (Local)
```bash
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn requests
ollama serve
uvicorn main:app --reload
```
Open `frontend.html` in your browser.

## Setup (Docker)
```bash
docker-compose up --build
docker exec -it code-review-ai-ollama-1 ollama pull llama3
```
