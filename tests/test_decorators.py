import io
import unittest
from contextlib import redirect_stdout

from recipecli.decorators import count_calls, log_calls, retry

class TestDecorators(unittest.TestCase):
    def test_log_calls_logs_and_metadata(self) -> None:
        @log_calls
        def add(a: int, b: int) -> int:
            """Складывает числа"""
            return a + b

        with self.assertLogs("recipecli", level="DEBUG") as captured:
            result = add(5, 3)

        self.assertEqual(result, 8)
        self.assertEqual(add.__name__, "add")
        self.assertEqual(add.__doc__, "Складывает числа")

        messages = "\n".join(captured.output)
        self.assertIn("Вызов add: args=(5, 3), kwargs={}", messages)
        self.assertIn("Результат add: 8", messages)

    
    def test_count_calls_counts(self) -> None:
        @count_calls
        def greet(name: str) -> str:
            return f"Hello, {name}"

        self.assertEqual(greet.call_count, 0) # type: ignore

        result = greet("Bob")
        greet("Anna")

        self.assertEqual(result, "Hello, Bob")
        self.assertEqual(greet.call_count, 2) # type: ignore

    def test_retry_attempts(self) -> None:
        attempts = 0

        @retry(3)
        def cooking() -> str:
            nonlocal attempts
            attempts += 1
        
            print(f"Попытка приготовления №{attempts}")
        
            if attempts < 3:
                raise ValueError("Блюдо ещё не готово")
        
            return "Блюдо приготовлено!"

        with redirect_stdout(io.StringIO()):
            result = cooking()

        self.assertEqual(result, "Блюдо приготовлено!")
        self.assertEqual(attempts, 3)
