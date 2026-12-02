"""Логирование вызовов, подсчёт вызовов и повторные попытки."""

import functools
from collections.abc import Callable
from typing import Any


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Выводит имя функции, аргументы и результат вызова."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Имя функции: {func.__name__}")
        print(
            f"Аргументы:\n"
            f"--args: {args}\n"
            f"--kwargs {kwargs}"
        )

        result = func(*args, **kwargs)

        print(f"Результат выполнения функции: {result}")

        return result

    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Подсчитывает вызовы функции."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1 # type: ignore
        return func(*args, **kwargs)

    wrapper.call_count = 0 # type: ignore
    return wrapper


def retry(
    times: int = 3,
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Повторяет вызов функции при исключении."""
    if times < 1:
        raise ValueError("Количество попыток должно быть положительным")

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as err:
                    print(f"Попытка {attempt} завершилась ошибкой: {err}")

                    if attempt == times:
                        raise

        return wrapper

    return decorator

