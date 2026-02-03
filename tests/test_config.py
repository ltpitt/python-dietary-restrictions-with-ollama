import importlib


def test_provider_default(monkeypatch):
    monkeypatch.delenv("PROVIDER", raising=False)
    import config
    importlib.reload(config)
    assert config.PROVIDER == "ollama"

def test_provider_env(monkeypatch):
    monkeypatch.setenv("PROVIDER", "openai")
    import config
    importlib.reload(config)
    assert config.PROVIDER == "openai"

def test_ollama_defaults(monkeypatch):
    monkeypatch.delenv("OLLAMA_API_BASE", raising=False)
    monkeypatch.delenv("OLLAMA_MODEL", raising=False)
    import config
    importlib.reload(config)
    assert config.OLLAMA_API_BASE == "http://localhost:11434"
    assert config.OLLAMA_MODEL == "llama3"

def test_openai_defaults(monkeypatch):
    monkeypatch.delenv("OPENAI_API_BASE", raising=False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    import config
    importlib.reload(config)
    assert config.OPENAI_API_BASE == "https://example.openai.com/v1"
    assert config.OPENAI_API_KEY == "sk-your-openai-key"
    assert config.OPENAI_MODEL == "gpt-4.1-nano"

def test_log_level_default(monkeypatch):
    monkeypatch.delenv("LOG_LEVEL", raising=False)
    import config
    importlib.reload(config)
    assert config.LOG_LEVEL == "INFO"
