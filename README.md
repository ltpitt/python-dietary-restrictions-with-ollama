
# python-dietary-restrictions-with-ollama

This project analyzes recipes for dietary restrictions using either a local LLM (Ollama) or OpenAI-compatible APIs (e.g., Vocareum). It is modular, secure, and production-ready.

## Features
- Analyze recipes for vegetarian, vegan, gluten-free, dairy-free, nut-free, egg-free, low-sodium, keto, paleo, and kosher restrictions
- Supports both Ollama and OpenAI/Vocareum backends
- Modular, maintainable codebase
- Secure API key management via `.env`
- Linting and formatting with Ruff

## Setup
1. Clone the repository
2. Create and activate a virtual environment:
	```bash
	python3 -m venv .venv
	source .venv/bin/activate
	```
3. Install dependencies:
	```bash
	pip install -r requirements.txt
	```
4. Copy `.env` and configure your API keys and settings:
	```bash
	cp .env.example .env  # or create .env manually
	# Edit .env to set your Ollama or OpenAI/Vocareum credentials
	```

## .env Example
```
PROVIDER=ollama  # or 'openai'
OLLAMA_API_BASE=http://localhost:11434
OLLAMA_MODEL=llama3
OPENAI_API_BASE=https://example.openai.com/v1
OPENAI_API_KEY=sk-...your-openai-key...
OPENAI_MODEL=gpt-4.1-nano
LOG_LEVEL=INFO
```

**Note:** `.env` is in `.gitignore` and should never be committed.

## Usage
Run the main script:
```bash
python3 dietary-restrictions-with-llm.py
```

## Linting and Formatting
Ruff is used for linting and code style:
```bash
ruff check .
```
All code should pass Ruff checks. Long prompt templates are exempted from line-length checks where appropriate.

## Testing
To be added: see `tests/` folder for future unit tests.
