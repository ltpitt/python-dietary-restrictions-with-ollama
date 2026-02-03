"""LLM client implementations for Ollama and OpenAI-compatible APIs."""

from typing import Dict, List, Optional

import requests
from loguru import logger


class LLMClient:
    """Base class for LLM clients."""

    def get_completion(
        self,
        messages: Optional[List[Dict[str, str]]] = None,
        system_prompt: Optional[str] = None,
        user_prompt: Optional[str] = None,
    ) -> Optional[str]:
        """Get a completion from the LLM."""
        raise NotImplementedError


class OllamaClient(LLMClient):
    """Ollama LLM client."""

    def __init__(self, api_base: str, model: str):
        """Initialize with Ollama API details."""
        self.api_base = api_base
        self.model = model
        self._validate()

    def _validate(self) -> None:
        """Validate Ollama is accessible."""
        try:
            response = requests.get(f"{self.api_base}/api/tags", timeout=5)
            response.raise_for_status()
            logger.info(f"✓ Connected to Ollama at {self.api_base}")
        except Exception as e:
            logger.error(f"✗ Cannot connect to Ollama: {e}")
            raise

    def get_completion(
        self,
        messages: Optional[List[Dict[str, str]]] = None,
        system_prompt: Optional[str] = None,
        user_prompt: Optional[str] = None,
    ) -> Optional[str]:
        """Get completion from Ollama."""
        prompt = ""
        if system_prompt:
            prompt += f"[SYSTEM]\n{system_prompt}\n"
        if user_prompt:
            prompt += f"[USER]\n{user_prompt}"
        elif messages:
            prompt += "\n".join(m.get("content", "") for m in messages)

        payload = {"model": self.model, "prompt": prompt, "stream": False}

        try:
            logger.debug(f"Requesting completion from Ollama ({self.model})")
            response = requests.post(
                f"{self.api_base}/api/generate", json=payload, timeout=60
            )
            response.raise_for_status()
            return response.json().get("response", "")
        except Exception as e:
            logger.error(f"Ollama request failed: {e}")
            return None


class OpenAIClient(LLMClient):
    """OpenAI-compatible API client."""

    def __init__(self, base_url: str, api_key: str, model: str):
        """Initialize with OpenAI API details."""
        from openai import OpenAI

        self.model = model
        self.client = OpenAI(base_url=base_url, api_key=api_key)
        logger.info(f"✓ OpenAI client configured ({model})")

    def get_completion(
        self,
        messages: Optional[List[Dict[str, str]]] = None,
        system_prompt: Optional[str] = None,
        user_prompt: Optional[str] = None,
    ) -> Optional[str]:
        """Get completion from OpenAI-compatible API."""
        messages = list(messages or [])
        if system_prompt:
            messages.insert(0, {"role": "system", "content": system_prompt})
        if user_prompt:
            messages.append({"role": "user", "content": user_prompt})

        try:
            logger.debug(f"Requesting completion from OpenAI ({self.model})")
            response = self.client.chat.completions.create(
                model=self.model, messages=messages, temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"OpenAI request failed: {e}")
            return None
