import unittest

from src.weathercli.decorators import count_calls, retry

class TestDecorators(unittest.TestCase):
    def test_count_calls(self) -> None:
        @count_calls
        def sample() -> int:
            return 1

        sample()
        sample()
        self.assertEqual(sample.call_count, 2)  # type: ignore[attr-defined]

    def test_retry_success(self) -> None:
        @retry(times=3)
        def ok() -> str:
            return "ok"

        self.assertEqual(ok(), "ok")

    def test_retry_fail(self) -> None:
        @retry(times=2)
        def bad() -> None:
            raise ValueError("boom")

        with self.assertRaises(ValueError):
            bad()