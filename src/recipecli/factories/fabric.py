"""Фабрики операций обработки ингредиентов и их композиции."""

from collections.abc import Callable


def create_slicer(thickness: float) -> Callable[[str], str]:
    """Создаёт операцию нарезки заданной толщины."""

    def slicer(name: str) -> str:
        return f"{name}_sliced_{thickness}mm"

    return slicer


def create_marinator(sauce: str) -> Callable[[str], str]:
    """Создаёт операцию маринования в заданном соусе."""

    def marinate(name: str) -> str:
        return f"{name}_in_{sauce}"

    return marinate


def create_heater(temperature: int) -> Callable[[str], str]:
    """Создаёт операцию нагрева до заданной температуры."""

    def heat(name: str) -> str:
        return f"{name}_heated_{temperature}C"

    return heat


def create_pipeline(
    operations: list[Callable[[str], str]],
) -> Callable[[str], str]:
    """Объединяет операции для последовательной обработки ингредиента."""

    def work(data: str) -> str:
        for func in operations:
            data = func(data)

        return data
    return work
