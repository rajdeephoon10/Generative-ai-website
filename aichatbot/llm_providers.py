import os
import requests
from dotenv import load_dotenv

load_dotenv()

# ---------- Ollama config ----------
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/chat")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3:latest")

# ---------- Groq config ----------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama3-8b-8192")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"


def chat_ollama(messages):
    """
    messages: list of dicts with role + content
    """
    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "stream": False,
    }

    try:
        res = requests.post(OLLAMA_URL, json=payload, timeout=120)
        res.raise_for_status()
        data = res.json()
        return data["message"]["content"]
    except Exception as e:
        return f"[Ollama Error] {e}"


def chat_groq(messages):
    """
    Chat using Groq OpenAI-compatible API.
    """
    if not GROQ_API_KEY:
        return "[Groq Error] GROQ_API_KEY is not set in .env"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": GROQ_MODEL,
        "messages": messages,
        "temperature": 0.7,
    }

    try:
        res = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=120)
        if res.status_code != 200:
            return f"[Groq Error] {res.status_code} {res.reason}: {res.text}"
        data = res.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"[Groq Error] {e}"
