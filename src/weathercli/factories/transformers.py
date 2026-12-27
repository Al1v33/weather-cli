def create_celsius_to_fahrenheit():
    """Возвращает функцию конвертации температуры C -> F."""
    def converter(temperatures):
        return [c * 9 / 5 + 32 for c in temperatures]
    return converter


def create_rainfall_filter(min_mm):
    """Возвращает функцию, оставляющую осадки >= min_mm."""
    def rainfall_filter(rainfalls):
        return [r for r in rainfalls if r >= min_mm]
    return rainfall_filter


def create_pressure_normalizer(reference):
    """Возвращает функцию нормализации давления относительно эталона."""
    def normalizer(pressures):
        return [p - reference for p in pressures]
    return normalizer


def create_pipeline(transformers):
    """Возвращает функцию, применяющую преобразователи слева направо."""
    def pipeline(data):
        current = data
        for transformer in transformers:
            current = transformer(current)
        return current
    return pipeline