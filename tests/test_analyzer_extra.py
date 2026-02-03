from analyzer import DietaryRestrictionsAnalyzer
from llm_clients import LLMClient


class DummyLLMClient(LLMClient):
    def get_completion(self, user_prompt=None, **kwargs):
        return (
            '{"vegetarian": {"classification": "satisfied", "explanation": "Test", '
            '"critical_ingredients": []}}'
        )

def test_analyzer_basic():
    analyzer = DietaryRestrictionsAnalyzer(DummyLLMClient())
    recipe = {
        "name": "Test Recipe",
        "ingredients": ["ingredient1"],
        "instructions": ["step1"]
    }
    result = analyzer.analyze(recipe)
    assert "vegetarian" in result
    assert "satisfied" in result

def test_format_prompt_structure():
    recipe = {
        "name": "Test Recipe",
        "ingredients": ["ingredient1", "ingredient2"],
        "instructions": ["step1", "step2"]
    }
    prompt = DietaryRestrictionsAnalyzer._format_prompt(recipe)
    assert "Test Recipe" in prompt
    assert "ingredient1" in prompt
    assert "step1" in prompt
    assert "vegetarian" in prompt

def test_analyze_handles_none_response():
    class NoneLLMClient(LLMClient):
        def get_completion(self, user_prompt=None, **kwargs):
            return None
    analyzer = DietaryRestrictionsAnalyzer(NoneLLMClient())
    recipe = {
        "name": "Test Recipe",
        "ingredients": ["ingredient1"],
        "instructions": ["step1"]
    }
    result = analyzer.analyze(recipe)
    assert result is None
