#! ruff: noqa: E501
"""Dietary restrictions analyzer for recipes."""

from typing import Any, Dict, Optional

import jinja2
from loguru import logger

from llm_clients import LLMClient


class DietaryRestrictionsAnalyzer:
    """Analyzes recipes for dietary restriction compatibility."""

    RESTRICTIONS = [
        "vegetarian",
        "vegan",
        "gluten-free",
        "dairy-free",
        "nut-free",
        "egg-free",
        "low-sodium",
        "keto",
        "paleo",
        "kosher",
    ]

    PROMPT = """  # noqa: E501
You are a dietary consultant specializing in food allergies and dietary restrictions.

Your task is to analyze the following recipe and determine whether it satisfies each dietary restriction in the list.
For each restriction, classify it as 'satisfied,' 'not satisfied,' or 'undeterminable' based on the recipe information.

Important context and definitions for dietary restrictions:
- Vegetarian: No meat, poultry, fish, or seafood. May include eggs and dairy.
- Vegan: No animal products whatsoever, including meat, dairy, eggs, honey.
- Gluten-free: No wheat, barley, rye, or derivatives. Note that regular all-purpose flour contains gluten.
- Dairy-free: No milk, cheese, butter, cream, or other dairy products.
- Nut-free: No tree nuts or peanuts.
- Egg-free: No eggs or products containing eggs.
- Low-sodium: Limited salt and naturally high-sodium ingredients; avoid added salt and processed foods high in sodium.
- Keto: Very low carbohydrate, high fat, moderate protein; avoid grains, sugar, and high-carb foods.
- Paleo: No grains, legumes, dairy, refined sugar, or processed foods; focus on meat, fish, fruits, vegetables, nuts.
- Kosher: Follows Jewish dietary laws (no pork, shellfish, mixing meat and dairy, etc.).

Guidelines for your analysis:
- Mark a restriction as 'satisfied' only if you are certain the recipe meets it.
- Mark a restriction as 'not satisfied' if any ingredient clearly violates it.
- Mark a restriction as 'undeterminable' if you lack sufficient information (e.g., exact type of broth, potential cross-contamination).
- For each classification, briefly explain your reasoning and identify specific ingredients that affect your decision.

Handling ambiguities:
- For 'vegetable oil' or unspecified oil, consider it plant-based unless otherwise noted.
- For 'broth' or 'stock' (e.g., chicken, beef, vegetable), if the type is not specified, mark as 'undeterminable' for restrictions like vegetarian, vegan, or kosher.
- For 'flavorings,' 'spices,' or 'natural flavors,' if the source is not specified and could affect a restriction, mark as 'undeterminable.'
- For processed foods (e.g., store-bought sauces, bouillon cubes), if ingredients are not fully listed, mark as 'undeterminable' for relevant restrictions.
- If there is a risk of cross-contamination (e.g., shared equipment, ambiguous labeling), mark as 'undeterminable' for allergies or strict dietary needs.

Example analysis for a simple recipe:

Recipe: Basic Pancakes
Ingredients:
- 1 cup all-purpose flour
- 2 tbsp sugar
- 1 tsp baking powder
- 1/2 tsp salt
- 1 egg
- 1 cup milk
- 2 tbsp butter, melted

Response:
{
    'vegetarian': {
        'classification': 'satisfied',
        'explanation': 'All ingredients are vegetarian; contains no meat, poultry, fish, or seafood.',
        'critical_ingredients': []
    },
    'vegan': {
        'classification': 'not satisfied',
        'explanation': 'Contains animal products.',
        'critical_ingredients': ['1 egg', '1 cup milk', '2 tbsp butter, melted']
    },
    'gluten-free': {
        'classification': 'not satisfied',
        'explanation': 'Contains all-purpose flour which contains gluten.',
        'critical_ingredients': ['1 cup all-purpose flour']
    }
}

Recipe to analyze: {{ recipe_name }}

Ingredients:
{{ recipe_ingredients }}

Instructions:
{{ recipe_instructions }}

Dietary Restrictions to Check:
{{ dietary_restrictions }}

Please format your response as a JSON object where:
- Each key is the name of a dietary restriction
- Each value is an object with properties:
    - 'classification': 'satisfied', 'not satisfied', or 'undeterminable'
    - 'explanation': brief reasoning for your classification
    - 'critical_ingredients': array of ingredients that determined your classification
"""

    def __init__(self, llm_client: LLMClient):
        """Initialize analyzer with an LLM client."""
        self.llm_client = llm_client

    def analyze(self, recipe: Dict[str, Any]) -> Optional[str]:
        """Analyze a recipe for dietary restrictions."""
        logger.info(f"Analyzing: {recipe['name']}")
        prompt = self._format_prompt(recipe)
        response = self.llm_client.get_completion(user_prompt=prompt)
        return response

    @staticmethod
    def _format_prompt(recipe: Dict[str, Any]) -> str:
        """Format the analysis prompt with recipe details."""
        ingredients = "\n".join(f"- {ing}" for ing in recipe["ingredients"])
        instructions = "\n".join(
            f"{i + 1}. {inst}" for i, inst in enumerate(recipe["instructions"])
        )
        restrictions = ", ".join(DietaryRestrictionsAnalyzer.RESTRICTIONS)

        return jinja2.Template(DietaryRestrictionsAnalyzer.PROMPT).render(
            recipe_name=recipe["name"],
            recipe_ingredients=ingredients,
            recipe_instructions=instructions,
            dietary_restrictions=restrictions,
        )
