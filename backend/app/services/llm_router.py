import requests
from app.core.config import OLLAMA_URL


def call_llm(prompt, model):

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    res = requests.post(OLLAMA_URL, json=payload)
    return res.json()["response"]


def route_model(task):

    if task == "strategy":
        return "phi3"
    elif task == "critique":
        return "mistral"
    else:
        return "tinyllama"