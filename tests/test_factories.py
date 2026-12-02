import unittest

from recipecli.factories import (
    create_heater,
    create_marinator,
    create_pipeline,
    create_slicer,
)


class TestFactories(unittest.TestCase):
    def test_slicer_adds_suffix(self) -> None:
        slicer = create_slicer(0.5)

        result = slicer("tomato")

        self.assertEqual(result, "tomato_sliced_0.5mm")

    def test_slicers_keep_independent_settings(self) -> None:
        thin_slicer = create_slicer(1)
        thick_slicer = create_slicer(5)

        self.assertEqual(thin_slicer("tomato"), "tomato_sliced_1mm")
        self.assertEqual(thick_slicer("tomato"), "tomato_sliced_5mm")
        self.assertEqual(thin_slicer("tomato"), "tomato_sliced_1mm")

    def test_pipeline_applies_operations_in_order(self) -> None:
        pipeline = create_pipeline([
            create_slicer(2),
            create_marinator("BBQ"),
            create_heater(180),
        ])

        result = pipeline("chicken")

        self.assertEqual(
            result,
            "chicken_sliced_2mm_in_BBQ_heated_180C",
        )