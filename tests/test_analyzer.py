from analyzer import DietaryRestrictionsAnalyzer
from llm_clients import LLMClient


class DummyLLMClient(LLMClient):
    def get_completion(self, user_prompt, **kwargs):
        # Return a canned response for testing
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
