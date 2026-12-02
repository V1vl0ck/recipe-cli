import unittest

from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer


class TestRecipe(unittest.TestCase):
    def test_recipe_empty_history(self) -> None:
        recipe = Recipe(['meat', 'rice'])

        self.assertEqual(len(recipe), 2)
        self.assertEqual(recipe.history(), [])

    def test_recipe_update_history_and_ingredients(self):
        recipe = Recipe(['meat'])

        recipe(create_slicer(0.3))

        self.assertEqual(recipe.history(), ['slicer'])
        self.assertEqual(str(recipe), f'Первые 3 ингредиента: {recipe._ingredients[:3]}')

    
