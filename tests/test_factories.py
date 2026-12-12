import pytest

from recipecli.factories import (
    create_heater,
    create_marinator,
    create_pipeline,
    create_slicer,
)


@pytest.fixture
def ingredient() -> str:
    return "carrot"

@pytest.mark.parametrize(
    "thickness, expected",
    [
        (1, "carrot_sliced_1mm"),
        (3, "carrot_sliced_3mm"),
        (0.5, "carrot_sliced_0.5mm"),
    ],
)
def test_slicer_adds_requested_thickness(
    ingredient: str,
    thickness: float,
    expected: str,
) -> None:
    slicer = create_slicer(thickness)

    result = slicer(ingredient)

    assert result == expected

@pytest.mark.parametrize(
    "sauce, expected",
    [
        ("soy", "carrot_in_soy"),
        ("tomato", "carrot_in_tomato"),
        ("BBQ", "carrot_in_BBQ"),
    ],
)
def test_marinator_adds_requested_sauce(
    ingredient: str,
    sauce: str,
    expected: str,
) -> None:
    marinator = create_marinator(sauce)

    result = marinator(ingredient)

    assert result == expected

@pytest.mark.parametrize(
    "temperature, expected",
    [
        (0, "carrot_heated_0C"),
        (100, "carrot_heated_100C"),
        (200, "carrot_heated_200C"),
    ],
)
def test_heater_adds_requested_temperature(
    ingredient: str,
    temperature: int,
    expected: str,
) -> None:
    heater = create_heater(temperature)

    result = heater(ingredient)

    assert result == expected

def test_pipeline_applies_operations_in_order(ingredient: str) -> None:
    pipeline = create_pipeline(
        [
            create_slicer(3),
            create_marinator("soy"),
            create_heater(180),
        ]
    )

    result = pipeline(ingredient)

    assert result == "carrot_sliced_3mm_in_soy_heated_180C"

def test_empty_pipeline_returns_input(ingredient: str) -> None:
    pipeline = create_pipeline([])

    result = pipeline(ingredient)

    assert result == ingredient

def test_slicers_keep_independent_thickness(ingredient: str) -> None:
    thin_slicer = create_slicer(1)
    thick_slicer = create_slicer(5)

    assert thin_slicer(ingredient) == "carrot_sliced_1mm"
    assert thick_slicer(ingredient) == "carrot_sliced_5mm"


