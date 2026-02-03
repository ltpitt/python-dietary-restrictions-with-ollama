"""
Dietary Restrictions Analyzer with LLM Backend.

Analyzes recipes against dietary restrictions using Ollama or OpenAI-compatible APIs.
"""

from loguru import logger

from analyzer import DietaryRestrictionsAnalyzer
from config import (
    LOG_LEVEL,
    OLLAMA_API_BASE,
    OLLAMA_MODEL,
    OPENAI_API_BASE,
    OPENAI_API_KEY,
    OPENAI_MODEL,
    PROVIDER,
)
from llm_clients import OllamaClient, OpenAIClient
from recipes import get_recipes

# Setup logging
logger.remove()
logger.add(lambda msg: print(msg, end=""), level=LOG_LEVEL)


def main():
    """Main entry point."""

    logger.info("=" * 70)
    logger.info("Dietary Restrictions Analyzer")
    logger.info("=" * 70)

    # Print config (mask API keys)
    logger.info(f"Provider: {PROVIDER}")
    if PROVIDER == "ollama":
        logger.info(f"Ollama API Base: {OLLAMA_API_BASE}")
        logger.info(f"Ollama Model: {OLLAMA_MODEL}")
    elif PROVIDER == "openai":
        logger.info(f"OpenAI API Base: {OPENAI_API_BASE}")
        logger.info(f"OpenAI Model: {OPENAI_MODEL}")
        logger.info(f"OpenAI API Key: {'***' if OPENAI_API_KEY else '(not set)'}")
    logger.info(f"Log Level: {LOG_LEVEL}")
    quit()

    # Create LLM client based on configuration
    if PROVIDER == "ollama":
        client = OllamaClient(OLLAMA_API_BASE, OLLAMA_MODEL)
    elif PROVIDER == "openai":
        client = OpenAIClient(OPENAI_API_BASE, OPENAI_API_KEY, OPENAI_MODEL)
    else:
        logger.error(f"Unknown provider: {PROVIDER}")
        return

    # Analyze recipes
    analyzer = DietaryRestrictionsAnalyzer(client)

    for recipe in get_recipes():
        result = analyzer.analyze(recipe)
        if result:
            print(f"\n{'─' * 70}")
            print(f"Analysis for: {recipe['name']}")
            print(f"{'─' * 70}")
            print(result)
        else:
            logger.error(f"Failed to analyze {recipe['name']}")


if __name__ == "__main__":
    main()
