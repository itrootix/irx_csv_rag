import requests
from app.config import OLLAMA_BASE_URL, EMBED_MODEL

def get_embedding(text):
    url = f"{OLLAMA_BASE_URL}/api/embeddings"

    response = requests.post(
        url,
        json={
            "model": EMBED_MODEL,
            "prompt": text
        }
    )

    data = response.json()

    if "embedding" not in data:
        raise Exception(f"Embedding failed: {data}")

    return data["embedding"]