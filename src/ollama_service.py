"""Local Ollama integration; no cloud API key is needed."""
from __future__ import annotations

import os
import requests

DEFAULT_MODEL = "deepseek-r1:8b"
DEFAULT_HOST = "http://localhost:11434"
DEFAULT_TIMEOUT = 600


def build_prompt(analysis: dict) -> str:
    missing = ", ".join(analysis["missing_skills"])
    matched = ", ".join(analysis["matched_skills"]) or "None yet"
    return f"""You are a supportive career mentor for a B.Tech CSE student.
Target role: {analysis['role']}
Readiness score: {analysis['readiness_score']}%
Current matching skills: {matched}
Skills to learn: {missing}

Create a concise, practical 4-week learning roadmap. Use Markdown headings and bullets. Explain why the highest-priority skills matter, include one small portfolio project, and avoid claiming that the student is job-ready. Keep the final answer below 180 words so all four weeks fit on screen."""


def generate_roadmap(analysis: dict, timeout: int | None = None) -> tuple[str | None, str | None]:
    """Return (roadmap, error) so the dashboard can fall back gracefully."""
    host = os.getenv("OLLAMA_HOST", DEFAULT_HOST).rstrip("/")
    model = os.getenv("OLLAMA_MODEL", DEFAULT_MODEL)
    timeout = timeout or int(os.getenv("OLLAMA_TIMEOUT", DEFAULT_TIMEOUT))
    try:
        response = requests.post(
            f"{host}/api/generate",
            json={
                "model": model,
                "prompt": build_prompt(analysis),
                "stream": False,
                "think": False,
                "keep_alive": "10m",
                # R1 may use tokens for internal reasoning before the visible answer.
                # This leaves enough room for that reasoning and all four roadmap weeks.
                "options": {"num_predict": 1200},
            },
            timeout=timeout,
        )
        response.raise_for_status()
        text = response.json().get("response", "").strip()
        return (text, None) if text else (None, "Ollama returned an empty response.")
    except requests.Timeout:
        return None, (
            f"The model did not finish within {timeout} seconds. "
            "Its first response can be slow on a CPU. Try again after running "
            "`ollama run deepseek-r1:8b` once in a separate terminal, or set "
            "OLLAMA_TIMEOUT=900."
        )
    except requests.RequestException as exc:
        return None, str(exc)
