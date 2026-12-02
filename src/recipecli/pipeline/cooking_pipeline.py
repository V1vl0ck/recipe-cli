"""Последовательная обработка ингредиентов конвейером операций."""

from collections.abc import Callable, Iterable, Iterator
from ..app_logging import write_log


class CookingPipeline:
    """Применяет операции к списку ингредиентов по порядку."""

    def __init__(self, operations: Iterable[Callable[[str], str]]) -> None:
        """Сохраняет операции в порядке их передачи."""
        self._operations = list(operations)

    def process(
        self,
        ingredients: list[str],
        *,
        verbose: bool = True,) -> list[str]:
        """Обрабатывает ингредиенты с необязательным выводом шагов."""
        for operation in self._operations:
            if verbose:
                print(f"Имя операции: {operation.__name__}")

            ingredients = [
                operation(ingredient) for ingredient in ingredients
            ]

            write_log(
                f"Применена операция: {operation.__name__}; "
                f"количество ингредиентов после операции: {len(ingredients)}"
            )

            if verbose:
                print(f"Промежуточный результат: {ingredients}")

        return ingredients

    def __len__(self) -> int:
        """Возвращает количество операций."""
        return len(self._operations)

    def __iter__(self) -> Iterator[Callable[[str], str]]:
        """Возвращает итератор по операциям."""
        return iter(self._operations)
    
