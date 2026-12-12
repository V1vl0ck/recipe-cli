import logging

import pytest

from recipecli.decorators import count_calls, log_calls, retry


@pytest.mark.parametrize("calls", [0, 1, 3])
def test_count_calls_tracks_calls(calls: int) -> None:
    @count_calls
    def operation() -> None:
        pass

    for _ in range(calls):
        operation()

    assert operation.call_count == calls

def test_log_calls_details(
    caplog: pytest.LogCaptureFixture,
) -> None:
    @log_calls
    def prepare(ingredient: str, *, sauce: str) -> str:
        return "prepared"

    with caplog.at_level(logging.DEBUG, logger="recipecli"):
        result = prepare("carrot", sauce="soy")

    messages = [
        record.getMessage()
        for record in caplog.records
        if record.name == "recipecli"
        and record.levelno == logging.DEBUG
    ]

    assert result == "prepared"
    assert messages == [
        "Вызов prepare: args=('carrot',), kwargs={'sauce': 'soy'}",
        "Результат prepare: prepared",
    ]

def test_count_calls_keeps_function_counters_independent() -> None:
    @count_calls
    def first() -> None:
        pass

    @count_calls
    def second() -> None:
        pass

    first()
    first()
    second()

    assert first.call_count == 2
    assert second.call_count == 1

def test_retry_succeeds_after_failures() -> None:
    attempts = 0

    @retry(times=3)
    def unstable_operation() -> str:
        nonlocal attempts
        attempts += 1

        if attempts < 3:
            raise ValueError("Temporary failure")

        return "success"

    result = unstable_operation()

    assert result == "success"
    assert attempts == 3

def test_retry_raises_after_all_attempts_fail() -> None:
    attempts = 0

    @retry(times=3)
    def failing_operation() -> None:
        nonlocal attempts
        attempts += 1
        raise ValueError("Operation failed")

    with pytest.raises(ValueError, match="Operation failed"):
        failing_operation()

    assert attempts == 3

def test_retry_stops_after_first_success() -> None:
    attempts = 0

    @retry(times=3)
    def successful_operation() -> str:
        nonlocal attempts
        attempts += 1
        return "success"

    result = successful_operation()

    assert result == "success"
    assert attempts == 1

@pytest.mark.parametrize(
    "decorator",
    [
        log_calls,
        count_calls,
        retry(times=3),
    ],
    ids=["log_calls", "count_calls", "retry"],
)
def test_decorators_preserve_function_metadata(decorator) -> None:
    def original_function() -> str:
        """Return the operation result."""
        return "result"

    decorated = decorator(original_function)

    assert decorated.__name__ == original_function.__name__
    assert decorated.__doc__ == original_function.__doc__
    assert decorated.__wrapped__ is original_function
