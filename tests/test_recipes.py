from recipes import get_recipes


def test_get_recipes_structure():
    recipes = get_recipes()
    assert isinstance(recipes, list)
    assert len(recipes) > 0
    for recipe in recipes:
        assert isinstance(recipe, dict)
        assert "name" in recipe
        assert "ingredients" in recipe
        assert "instructions" in recipe
        assert isinstance(recipe["ingredients"], list)
        assert isinstance(recipe["instructions"], list)

def test_get_recipes_content():
    recipes = get_recipes()
    names = [r["name"] for r in recipes]
    assert "Classic Spaghetti Bolognese" in names
    assert "Vegetable Stir Fry" in names
