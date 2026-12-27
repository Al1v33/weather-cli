class WeatherReport:
    """Отчёт о погоде: хранит данные и применяет преобразователи."""

    def __init__(self, data):
        self._data = list(data)
        self._history = []

    def __call__(self, transformer):
        self._data = transformer(self._data)
        self._history.append(transformer.__name__)
        return self

    def __len__(self):
        return len(self._data)

    def __str__(self):
        preview = self._data[:5]
        return f"WeatherReport({preview}, всего: {len(self._data)})"

    def history(self):
        return list(self._history)