from unittest.mock import patch

import pytest

from llm_clients import OllamaClient, OpenAIClient


# OllamaClient tests
def test_ollama_client_validate_success():
    with patch("requests.get") as mock_get:
        mock_get.return_value.raise_for_status = lambda: None
        client = OllamaClient("http://localhost:11434", "llama3")
        assert client.api_base == "http://localhost:11434"
        assert client.model == "llama3"

def test_ollama_client_validate_failure():
    import requests
    with patch(
        "requests.get",
        side_effect=requests.exceptions.RequestException("fail"),
    ):
        with pytest.raises(requests.exceptions.RequestException):
            OllamaClient("http://badhost", "llama3")

# OpenAIClient tests
def test_openai_client_init(monkeypatch):
    class DummyOpenAI:
        def __init__(self, base_url, api_key):
            self.base_url = base_url
            self.api_key = api_key
        class chat:
            class completions:
                @staticmethod
                def create(model, messages, temperature):
                    class Choice:
                        class Message:
                            content = "test"
                        message = Message()
                    class Response:
                        choices = [Choice()]
                    return Response()
    monkeypatch.setattr("openai.OpenAI", DummyOpenAI)
    client = OpenAIClient("http://api", "key", "model")
    assert client.model == "model"
    assert client.client.base_url == "http://api"
    assert client.client.api_key == "key"

def test_openai_client_get_completion(monkeypatch):
    class DummyOpenAI:
        def __init__(self, base_url, api_key):
            self.base_url = base_url
            self.api_key = api_key
        class chat:
            class completions:
                @staticmethod
                def create(model, messages, temperature):
                    class Choice:
                        class Message:
                            content = "test"
                        message = Message()
                    class Response:
                        choices = [Choice()]
                    return Response()
    monkeypatch.setattr("openai.OpenAI", DummyOpenAI)
    client = OpenAIClient("http://api", "key", "model")
    result = client.get_completion(messages=[{"role": "user", "content": "hi"}])
    assert result == "test"
