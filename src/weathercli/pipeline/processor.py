class WeatherPipeline:
    """Конвейер последовательной обработки погодных данных."""

    def __init__(self, transformers):
        self._transformers = list(transformers)

    def process(self, data):
        current = data
        for transformer in self._transformers:
            current = transformer(current)
            print(f"[PIPELINE] {transformer.__name__} -> {current}")
        return current

    def __len__(self):
        return len(self._transformers)

    def __iter__(self):
        return iter(self._transformers)