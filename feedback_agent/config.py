
import os

os.environ["OPENAI_API_KEY"] = "ollama"

LLM_CONFIG = {
    "model": "llama3.1:8b",
    "api_key": "ollama",
    "base_url": "http://localhost:11434/v1",
    "price": [0.0, 0.0],
}

