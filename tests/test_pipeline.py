import unittest

from src.weathercli.factories import create_celsius_to_fahrenheit
from src.weathercli.pipeline import WeatherPipeline

class TestWeatherPipeline(unittest.TestCase):
    def test_process(self) -> None:
        pipeline = WeatherPipeline([create_celsius_to_fahrenheit()])
        self.assertEqual(pipeline.process([0, 10]), [32.0, 50.0])

    def test_len(self) -> None:
        pipeline = WeatherPipeline(
            [create_celsius_to_fahrenheit(), create_celsius_to_fahrenheit()]
        )
        self.assertEqual(len(pipeline), 2)