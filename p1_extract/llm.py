import time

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
def stream_text(prompt: str, system: str | None = None, **kw):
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
    stream = client.chat.completions.create(
        model=cfg["model"],
        messages=messages,
        stream=True,
        **kw
    )
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
             yield chunk.choices[0].delta.content

def time_to_first_token(prompt: str, **kw) -> tuple[float, float]:
     a = time.perf_counter()
     ttft = None
     for _ in stream_text(prompt, **kw):
          if ttft is None:
               ttft = time.perf_counter() - a
     total = (time.perf_counter() - a)
     return (ttft, total)
chunks = list(stream_text("Count from 1 to 5."))
print(len(chunks) > 1) # True
print("".join(chunks).strip() != "") # True
ttft, total = time_to_first_token("Count from 1 to 5.")
print(0 < ttft <= total) # True
print(isinstance(ttft, float) and isinstance(total, float)) # True