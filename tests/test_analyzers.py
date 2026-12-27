import unittest

from src.weathercli.analyzers import WeatherReport
from src.weathercli.factories import create_celsius_to_fahrenheit

class TestWeatherReport(unittest.TestCase):
    def test_len_and_history(self) -> None:
        report = WeatherReport([0, 10, 20])
        self.assertEqual(len(report), 3)
        report(create_celsius_to_fahrenheit())
        self.assertEqual(len(report.history()), 1)
        self.assertEqual(report._data, [32.0, 50.0, 68.0])

    def test_str(self) -> None:
        report = WeatherReport([1, 2, 3])
        self.assertIn("WeatherReport", str(report))