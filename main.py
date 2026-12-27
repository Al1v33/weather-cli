import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import List

from src.weathercli import WeatherPipeline, WeatherReport, __version__
from src.weathercli.decorators import count_calls, log_calls, retry
from src.weathercli.factories import (
    create_celsius_to_fahrenheit,
    create_pressure_normalizer,
    create_rainfall_filter,
)

LOG_PATH = Path("data/app.log")

class DataFormatError(Exception):
    """Битый формат входных данных (невалидный JSON / не числа)."""

def write_log(level: str, message: str) -> None:
    """Дописывает строку в журнал data/app.log с временной меткой."""
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_PATH.open("a", encoding="utf-8") as log_file:
        log_file.write(f"[{timestamp}] [{level}] {message}\n")

def parse_args():
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="weathercli",
        description="Обработка данных метеостанции (список чисел).",
    )
    parser.add_argument("-i", "--input", required=True, help="путь к входному файлу")
    parser.add_argument(
        "-o",
        "--output",
        default="data/output.txt",
        help="путь к выходному файлу (по умолчанию data/output.txt)",
    )
    parser.add_argument(
        "-m",
        "--mode",
        choices=["process", "analyze", "stats"],
        default="process",
        help="режим работы: process | analyze | stats",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="подробный вывод")
    parser.add_argument(
        "--to-fahrenheit",
        action="store_true",
        help="конвертировать температуры из C в F",
    )
    parser.add_argument(
        "--min-mm",
        type=float,
        default=None,
        help="оставить значения >= порога (мм осадков)",
    )
    parser.add_argument(
        "--pressure-reference",
        type=float,
        default=None,
        help="нормализовать давление относительно эталона",
    )
    return parser.parse_args()

def build_transformers(args: argparse.Namespace) -> list:
    """Собирает список преобразователей по аргументам CLI."""
    transformers = []
    if args.to_fahrenheit:
        transformers.append(create_celsius_to_fahrenheit())
    if args.min_mm is not None:
        transformers.append(create_rainfall_filter(args.min_mm))
    if args.pressure_reference is not None:
        transformers.append(create_pressure_normalizer(args.pressure_reference))
    return transformers

def load_data(path: Path) -> List[float]:
    """Читает список float из .txt или .json.

    Raises:
        FileNotFoundError: файла нет.
        IsADirectoryError: путь — папка.
        PermissionError: нет прав на чтение.
        DataFormatError: битый JSON / неверная структура.
    """
    if not path.exists():
        raise FileNotFoundError(f"файл не найден: {path}")
    if not path.is_file():
        raise IsADirectoryError(f"путь не является файлом: {path}")

    text = path.read_text(encoding="utf-8")

    if not text.strip():
        print("Предупреждение: файл пуст — работаю с пустыми данными")
        write_log("WARNING", f"Пустой файл: {path}")
        return []

    if path.suffix == ".json":
        try:
            raw = json.loads(text)
        except json.JSONDecodeError as exc:
            raise DataFormatError(f"битый JSON: {exc}") from exc
        if not isinstance(raw, list):
            raise DataFormatError("JSON должен быть списком чисел")
        try:
            return [float(x) for x in raw]
        except (TypeError, ValueError) as exc:
            raise DataFormatError(f"элементы JSON не числа: {exc}") from exc

    try:
        return [float(line.strip()) for line in text.splitlines() if line.strip()]
    except ValueError as exc:
        raise DataFormatError(f"не число в строке .txt: {exc}") from exc

def save_data(path: Path, data: List[float]) -> None:
    """Сохраняет список float в текстовый файл."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "\n".join(str(value) for value in data)
    if text:
        text += "\n"
    path.write_text(text, encoding="utf-8")

# ---------------------------------------------------------------------------
# Обёртки, на которые навешены декораторы из ЛР №8.
# Декораторы применяются здесь, а не внутри самих классов/фабрик —
# логика ЛР №8 остаётся нетронутой.
# ---------------------------------------------------------------------------

def make_process(data: List[float], transformers: list, verbose: bool) -> List[float]:
    """Внутренняя функция для режима process (обёрнута @count_calls)."""
    if not transformers:
        print("Фильтры не заданы — возвращаю исходные данные")
        return data
    return WeatherPipeline(transformers).process(data)

counted_process = count_calls(make_process)

def make_analyze(data: List[float], transformers: list, verbose: bool) -> List[float]:
    """Внутренняя функция для режима analyze (обёрнута @count_calls)."""
    report = WeatherReport(data)
    for transformer in transformers:
        report(transformer)
        if verbose:
            print(f"[ANALYZE] после {transformer.__name__}: {report}")
    print(f"Размер отчёта: {len(report)}")
    print(f"История: {report.history()}")
    print(f"Итог: {report}")
    return report._data

counted_analyze = count_calls(make_analyze)

def make_stats(data: List[float]) -> List[float]:
    """Внутренняя функция для режима stats (обёрнута @count_calls)."""
    if not data:
        print("Нет данных для статистики")
        return data
    print(f"Количество: {len(data)}")
    print(f"Минимум: {min(data)}")
    print(f"Максимум: {max(data)}")
    print(f"Среднее: {sum(data) / len(data):.2f}")
    print(f"Уникальных: {len(set(data))}")
    return data

counted_stats = count_calls(make_stats)

def mode_process(data: List[float], args: argparse.Namespace) -> List[float]:
    """Режим process: вызывает обёртку (при --verbose оборачивает @log_calls)."""
    transformers = build_transformers(args)
    fn = log_calls(counted_process) if args.verbose else counted_process
    return fn(data, transformers, args.verbose)

def mode_analyze(data: List[float], args: argparse.Namespace) -> List[float]:
    """Режим analyze: вызывает обёртку (при --verbose оборачивает @log_calls)."""
    transformers = build_transformers(args)
    fn = log_calls(counted_analyze) if args.verbose else counted_analyze
    return fn(data, transformers, args.verbose)

def mode_stats(data: List[float], args: argparse.Namespace) -> List[float]:
    """Режим stats: вызывает обёртку (при --verbose оборачивает @log_calls)."""
    fn = log_calls(counted_stats) if args.verbose else counted_stats
    return fn(data)

@retry(times=3)
def load_data_with_retry(path: Path) -> List[float]:
    """Читает данные с повторами (декоратор @retry из ЛР №8)."""
    return load_data(path)

def main():
    """Точка входа. Возвращает код выхода."""
    args = parse_args()
    write_log("INFO", f"Запуск weathercli v{__version__}, args={vars(args)}")

    input_path = Path(args.input)
    try:
        data = load_data_with_retry(input_path)
    except FileNotFoundError as exc:
        print(f"Ошибка: {exc}")
        write_log("ERROR", str(exc))
        return 1
    except (IsADirectoryError, PermissionError) as exc:
        print(f"Ошибка: {exc}")
        write_log("ERROR", str(exc))
        return 1
    except DataFormatError as exc:
        print(f"Ошибка формата: {exc}")
        write_log("ERROR", str(exc))
        return 3

    write_log("INFO", f"Загружен файл: {input_path} ({len(data)} значений)")

    if args.mode == "process":
        result = mode_process(data, args)
        write_log("INFO", f"process: {len(result)} значений после обработки")
    elif args.mode == "analyze":
        result = mode_analyze(data, args)
        write_log("INFO", f"analyze: {len(result)} значений после обработки")
    else:
        result = mode_stats(data, args)
        write_log("INFO", "stats: статистика выведена")

    output_path = Path(args.output)
    try:
        save_data(output_path, result)
    except PermissionError as exc:
        print(f"Ошибка: нет прав на запись: {exc}")
        write_log("ERROR", f"Нет прав на запись: {exc}")
        return 2
    except OSError as exc:
        print(f"Ошибка записи: {exc}")
        write_log("ERROR", f"Ошибка записи: {exc}")
        return 2

    write_log("INFO", f"Сохранено: {output_path} ({len(result)} значений)")
    write_log("INFO", "Завершено успешно")
    return 0

if __name__ == "__main__":
    sys.exit(main())