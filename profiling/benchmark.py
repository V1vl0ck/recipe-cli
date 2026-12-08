import timeit
from pathlib import Path

from recipecli.analyzers import Recipe
from recipecli.factories import (
    create_heater,
    create_marinator,
    create_pipeline,
    create_slicer,
)
from recipecli.logger import setup_logging
from recipecli.pipeline import CookingPipeline

def process_recipe(ingredients, operations) -> None:
        recipe = Recipe(ingredients)
        for operation in operations:
            recipe(operation)


def main() -> None:
    logger = setup_logging(Path("data/app.log"))

    ingredients = ["tomato", "chicken", "potato"]
    operations = [
        create_slicer(2.5),
        create_marinator("BBQ"),
        create_heater(180),
    ]
    slicer, marinator, heater = operations
    pipeline = create_pipeline(operations)
    cooking_pipeline = CookingPipeline(operations)


    benchmarks = {
        "Нарезка": lambda: [slicer(item) for item in ingredients],
        "Маринование": lambda: [marinator(item) for item in ingredients],
        "Нагрев": lambda: [heater(item) for item in ingredients],
        "create_pipeline": lambda: [
            pipeline(item) for item in ingredients
        ],
        "CookingPipeline.process": lambda: cooking_pipeline.process(
            ingredients
        ),
        "Recipe": lambda: process_recipe(ingredients, operations),
    }

    number = 1000

    logger.info(
        "timeit: ингредиентов — %s, повторений — %s",
        len(ingredients),
        number,
    )

    for name, function in benchmarks.items():
        elapsed = timeit.timeit(stmt=function, number=number)
        logger.info("%s: %.6f сек за %s повторений", name, elapsed, number)


if __name__ == "__main__":
    main()