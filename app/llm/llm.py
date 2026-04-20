import requests
from app.config import OLLAMA_BASE_URL, LLM_MODEL

def query_llm(prompt):
    url = f"{OLLAMA_BASE_URL}/api/generate"

    response = requests.post(
        url,
        json={
            "model": LLM_MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    data = response.json()

    if "response" not in data:
        raise Exception(f"LLM failed: {data}")

    return data["response"]