
"""Configuration for LLM backend selection and API settings."""

import os

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ============================================================================
# CONFIGURATION - Modify these to switch backends and API details
# ============================================================================

PROVIDER = os.getenv("PROVIDER", "ollama")  # "ollama" or "openai"


# Ollama configuration
OLLAMA_API_BASE = os.getenv("OLLAMA_API_BASE", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")


# OpenAI-compatible configuration (e.g., Vocareum)
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://example.openai.com/v1")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "sk-your-openai-key")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-nano")


# Logging level: "INFO" or "DEBUG"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


