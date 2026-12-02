import io
import unittest
from contextlib import redirect_stdout

from recipecli.factories import create_heater, create_marinator
from recipecli.pipeline import CookingPipeline


class TestCookingPipeline(unittest.TestCase):
    def test_process_operations(self) -> None:
        pipeline = CookingPipeline([create_heater(180), create_marinator('BBQ')])

        ingredients = ["chicken", "potato"]

        with redirect_stdout(io.StringIO()):
            result = pipeline.process(ingredients)

        self.assertEqual(
            result,
            [
                "chicken_heated_180C_in_BBQ",
                "potato_heated_180C_in_BBQ",
            ],
        )
        self.assertEqual(ingredients, ["chicken", "potato"])

    def test_pipeline_operations_len_and_list(self) -> None:
        operations = [
            create_marinator("BBQ"),
            create_heater(180),
        ]
        pipeline = CookingPipeline(operations)

        self.assertEqual(len(pipeline), 2)
        self.assertEqual(list(pipeline), operations)
