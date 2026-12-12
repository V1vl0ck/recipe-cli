from collections.abc import Callable

import pytest

from recipecli.factories import create_heater, create_slicer
from recipecli.pipeline import CookingPipeline


#pytest
@pytest.fixture
def operations() -> list[Callable[[str], str]]:
    return [
        create_slicer(2),
        create_heater(180),
    ]

def test_pipeline_process_applies_operations_in_order(
    operations: list[Callable[[str], str]],
) -> None:
    pipeline = CookingPipeline(operations)

    result = pipeline.process(["carrot", "potato"])

    assert result == [
        "carrot_sliced_2mm_heated_180C",
        "potato_sliced_2mm_heated_180C",
    ]

def test_pipeline_len_matches_operation_count(
    operations: list[Callable[[str], str]],
) -> None:
    pipeline = CookingPipeline(operations)

    assert len(pipeline) == 2

def test_pipeline_iteration_preserves_operations_and_order(
    operations: list[Callable[[str], str]],
) -> None:
    pipeline = CookingPipeline(operations)

    assert list(pipeline) == operations

def test_pipeline_process_preserves_input_list(
    operations: list[Callable[[str], str]],
) -> None:
    pipeline = CookingPipeline(operations)
    ingredients = ["carrot", "potato"]

    pipeline.process(ingredients)

    assert ingredients == ["carrot", "potato"]