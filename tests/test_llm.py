import os
from p1_extract.llm import get_config, complete


def test_get_config_defaults(monkeypatch):
    for k in ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL"):
        monkeypatch.delenv(k, raising=False)

    cfg = get_config()
    assert cfg["base_url"] == "http://localhost:11434/v1"
    assert cfg["api_key"] == "ollama"
    assert cfg["model"] == "llama3.2:3b"


def test_get_config_override(monkeypatch):
    monkeypatch.setenv("LLM_MODEL", "other")
    assert get_config()["model"] == "other"


def test_complete_live():
    reply = complete("Say hi in one word.")
    assert isinstance(reply, str)
    assert len(reply.strip()) > 0