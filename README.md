# SkillGap AI

SkillGap AI is a beginner-friendly Streamlit project for B.Tech CSE students.
It compares current skills with a target career's weighted skill profile, shows a
readiness score and learning gaps, then asks a **local Ollama model** to create a
personalized learning roadmap.

## What changed

This version uses **Ollama** instead of Gemini. It has no Gemini package, API
key, or cloud configuration. The default local model is `deepseek-r1:8b`.

## Architecture

```text
Student skills + target role
        ↓
Pandas skill dataset + Python matching engine
        ↓
Readiness score, matched skills, priority gaps
        ↓
Ollama local API (deepseek-r1:8b)
        ↓
Personalized four-week roadmap
```

## Setup (Windows)

1. Install [Ollama](https://ollama.com/) and make sure it is running.
2. Download the model once:

   ```powershell
   ollama pull deepseek-r1:8b
   ```

3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies and start the dashboard:

   ```powershell
   pip install -r requirements.txt
   streamlit run app.py
   ```

Open the local address Streamlit prints in the terminal.

## Ollama configuration

The application calls `http://localhost:11434/api/generate`. The model defaults
to `deepseek-r1:8b`. To use a different local server, model, or timeout, copy
`.env.example` to `.env` and set `OLLAMA_HOST` or `OLLAMA_MODEL` before starting
the app. The default timeout is now ten minutes because `deepseek-r1:8b` can be
slow on a CPU. You can set `OLLAMA_TIMEOUT=900` if it still needs more time.

If Ollama is stopped or the model is unavailable, the dashboard still shows the
data-science skill analysis and a simple fallback learning plan.

## Test

Run from the project folder:

```powershell
py -m pytest
```

The tests check input normalization and skill-gap scoring. The Ollama call is not
made during automated tests because it needs the local Ollama service and model.

## Project structure

```text
SkillGap-AI/
├── app.py
├── data/                 # role skills and curated resources
├── src/                  # analysis and local Ollama integration
├── tests/
├── requirements.txt
└── .env.example
```
