import unittest

from src.weathercli.factories import (
    create_celsius_to_fahrenheit,
    create_pipeline,
    create_pressure_normalizer,
    create_rainfall_filter,
)

class TestFactories(unittest.TestCase):
    def test_celsius_to_fahrenheit(self) -> None:
        result = create_celsius_to_fahrenheit()([0, 10, 20])
        self.assertEqual(result, [32.0, 50.0, 68.0])

    def test_rainfall_filter(self) -> None:
        result = create_rainfall_filter(5.0)([0.5, 3.0, 5.0, 12.0, 7.5])
        self.assertEqual(result, [5.0, 12.0, 7.5])

    def test_pressure_normalizer(self) -> None:
        result = create_pressure_normalizer(750)([750, 760, 740])
        self.assertEqual(result, [0, 10, -10])

    def test_pipeline(self) -> None:
        pipe = create_pipeline(
            [create_celsius_to_fahrenheit(), create_pressure_normalizer(0)]
        )
        self.assertEqual(pipe([0, 10]), [32.0, 50.0])