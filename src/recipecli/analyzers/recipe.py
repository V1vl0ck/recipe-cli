"""Ингредиенты рецепта и история их обработки."""

from collections.abc import Callable, Iterable


class Recipe:
    """Хранит ингредиенты и историю их обработки."""

    def __init__(self, ingredients: Iterable[str]) -> None:
        """Сохраняет копию исходных ингредиентов."""
        self._ingredients = list(ingredients)
        self._history: list[str] = []

    def __call__(self, operation: Callable[[str], str]) -> None:
        """Применяет операцию и записывает её имя в историю."""
        self._ingredients = [
            operation(ingredient) for ingredient in self._ingredients
        ]

        self._history.append(operation.__name__)

    def __len__(self) -> int:
        """Возвращает количество ингредиентов."""
        return len(self._ingredients)

    def __str__(self) -> str:
        """Показывает первые три ингредиента."""
        return f"Первые 3 ингредиента: {self._ingredients[:3]}"

    def history(self) -> list[str]:
        """Возвращает копию списка имён применённых операций."""
        return self._history.copy()

