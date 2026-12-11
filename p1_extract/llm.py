from openai import OpenAI  
from dotenv import load_dotenv
import os

def get_config():
    load_dotenv()
    return {
        "api_key": os.environ.get("LLM_API_KEY", "ollama"),
        "base_url": os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1"),
        "model": os.environ.get("LLM_MODEL", "llama3.2:3b")
    }
def complete(prompt: str, system: str | None = None, **kw):
    cfg = get_config()
    client = OpenAI(base_url=cfg["base_url"],
                    api_key=cfg["api_key"],
            )
    messages = []
    if system is not None:
            messages.append({"role": "system",
                            "content": system})
    messages.append({"role": "user",
                    "content": prompt})
    response = client.chat.completions.create(
        model=cfg["model"],
        messages=messages,
        **kw
    )

    return response.choices[0].message.content
