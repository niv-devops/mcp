import requests
import os

OLLAMA_URL = os.getenv("OLLAMA_HOST", "http://localhost:11434")

def call_llm(prompt):
    """
    Call the local LLM via HTTP (used inside Docker Compose).
    """
    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={"model": "mistral", "prompt": prompt, "stream": False},
            timeout=60
        )
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except requests.exceptions.RequestException as e:
        return f"[Error communicating with LLM at {OLLAMA_URL}]: {e}"
