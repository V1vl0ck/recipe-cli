import pytest

from recipecli.analyzers import Recipe
from recipecli.factories import create_heater, create_slicer


@pytest.fixture
def recipe() -> Recipe:
    return Recipe(["carrot", "potato"])

def test_recipe_len_matches_ingredient_count(recipe: Recipe) -> None:
    assert len(recipe) == 2

def test_recipe_call_transforms_all_ingredients(recipe: Recipe) -> None:
    recipe(create_slicer(2))

    assert str(recipe) == (
        "Первые 3 ингредиента: "
        "['carrot_sliced_2mm', 'potato_sliced_2mm']"
    )

def test_recipe_history_starts_empty(recipe: Recipe) -> None:
    assert recipe.history() == []

def test_recipe_history_records_operations_in_order(recipe: Recipe) -> None:
    recipe(create_slicer(2))
    recipe(create_heater(180))

    assert recipe.history() == ["slicer", "heat"]

def test_recipe_str_shows_first_three_ingredients() -> None:
    recipe = Recipe(["carrot", "potato", "tomato", "onion"])

    assert str(recipe) == (
        "Первые 3 ингредиента: "
        "['carrot', 'potato', 'tomato']"
    )

def test_recipe_history_returns_independent_copy(recipe: Recipe) -> None:
    recipe(create_slicer(2))

    history = recipe.history()
    history.append("unexpected_operation")

    assert recipe.history() == ["slicer"]
    
