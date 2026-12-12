import pytest

from recipecli.decorators import retry
from recipecli.factories import create_slicer
from recipecli.pipeline import CookingPipeline


def test_pipeline_process_accepts_empty_ingredients() -> None:
    pipeline = CookingPipeline([create_slicer(2)])

    assert pipeline.process([]) == []

def test_pipeline_process_accepts_single_ingredient() -> None:
    pipeline = CookingPipeline([create_slicer(2)])

    assert pipeline.process(["carrot"]) == ["carrot_sliced_2mm"]

@pytest.mark.parametrize("times", [0, -1])
def test_retry_rejects_non_positive_attempt_count(times: int) -> None:
    with pytest.raises(
        ValueError,
        match="Количество попыток должно быть положительным",
    ):
        retry(times=times)

def test_slicer_accepts_empty_name() -> None:
    slicer = create_slicer(2)

    assert slicer("") == "_sliced_2mm"