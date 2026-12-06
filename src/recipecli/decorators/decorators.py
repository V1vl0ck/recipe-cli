"""Логирование вызовов, подсчёт вызовов и повторные попытки."""

import logging
import functools
from collections.abc import Callable
from typing import Any

logger = logging.getLogger("recipecli")

def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Логирует имя функции, аргументы и результат."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug(
            "Вызов %s: args=%s, kwargs=%s",
            func.__name__, args, kwargs,
        )

        result = func(*args, **kwargs)

        logger.debug(
            "Результат %s: %s",
            func.__name__, result,
        )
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
                    logger.warning(
                        "Попытка %s/%s завершилась ошибкой: %s",
                        attempt, times, err,
                    )

                    if attempt == times:
                        raise

        return wrapper

    return decorator

