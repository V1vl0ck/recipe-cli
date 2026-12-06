"""Последовательная обработка ингредиентов конвейером операций."""

from collections.abc import Callable, Iterable, Iterator
import logging


logger = logging.getLogger("recipecli")


class CookingPipeline:
    """Применяет операции к списку ингредиентов по порядку."""

    def __init__(self, operations: Iterable[Callable[[str], str]]) -> None:
        """Сохраняет операции в порядке их передачи."""
        self._operations = list(operations)

    def process(self, ingredients: list[str]) -> list[str]:
        """Применяет операции и логирует промежуточные результаты."""
        for operation in self._operations:
            logger.debug("Имя операции: %s", operation.__name__)

            ingredients = [
                operation(ingredient)
                for ingredient in ingredients
            ]

            logger.debug("Промежуточный результат: %s", ingredients)

        return ingredients

    def __len__(self) -> int:
        """Возвращает количество операций."""
        return len(self._operations)

    def __iter__(self) -> Iterator[Callable[[str], str]]:
        """Возвращает итератор по операциям."""
        return iter(self._operations)
    
