# weather-cli

[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

CLI-утилита для обработки данных метеостанции.


## 1. Название и описание
**weather-cli** — консольная утилита для фильтрации и преобразования показаний метеостанции (температура, осадки, давление).

## 2. Вариант и предметная область
- **Вариант ЛР № 8:** Closure_4 — «Метеостанция (Weather Station)»
- **Предметная область:** показания метеостанции (температура, осадки, давление)
- **Тип входных данных:** `list[float]`

## 3. Обоснование формата входных данных
Данные — плоский список чисел, поэтому выбран `.txt` с одним числом в строке: его проще редактировать вручную и не нужен JSON-парсер. Дополнительно поддерживается `.json` (массив чисел).

## 4. Структура проекта

```
weather-cli/
├── main.py                         # точка входа CLI (argparse)
├── data/
│   ├── input.txt                   # входные данные (коммитится)
│   ├── output.txt                  # результат (в .gitignore)
│   └── app.log                     # журнал (в .gitignore)
├── src/
│   └── weathercli/
│       ├── __init__.py             # __version__, публичный API
│       ├── factories/              # Задание 1 ЛР №8: фабрики-замыкания
│       ├── decorators/             # Задание 2 ЛР №8: @log_calls, @count_calls, @retry
│       ├── analyzers/              # Задание 3 ЛР №8: WeatherReport
│       └── pipeline/               # Задание 4 ЛР №8: WeatherPipeline
├── tests/                          # юнит-тесты (unittest)
├── examples/
│   └── demo_usage.sh               # примеры запуска
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```


## 5. Установка и требования к Python
- **Python:** 3.10+ (используются `X | None` в аннотациях типов)
- **Зависимости:** отсутствуют — только стандартная библиотека

```bash
git clone https://github.com/Al1v33/weather-cli.git
cd weather-cli

# Linux / macOS / Git Bash:
export PYTHONPATH=src
# Windows PowerShell:
# $env:PYTHONPATH="src"
```

## 6. Примеры запуска

```bash
# 1) process: конвертация температур C -> F с подробным выводом
py main.py -i data/input.txt -o data/output.txt --mode process --to-fahrenheit -v
```
```bash
# 2) analyze: применить фильтр осадков через WeatherReport и показать историю
py main.py -i data/input.txt --mode analyze --min-mm 5 -v
```

```bash
# 3) stats: сводная статистика по данным
py main.py -i data/input.txt --mode stats
``` 
```bash
# 4) process: нормализация давления относительно эталона
py main.py -i data/input.txt --mode process --pressure-reference 750
```

```bash
# 5) комбинация нескольких преобразователей
py main.py -i data/input.txt --mode process --to-fahrenheit --min-mm 5 -v
```
```bash
# 6) справка
py main.py --help
```
## 7. Формат входного файла
Основной формат — .txt, одно число в строке:
```bash
1.0
10.0
4.0
12.0
7.0
```
Дополнительно — .json (массив чисел):
```bash
[1.0, 10.0, 4.0, 12.0, 7.0]
```
## 8. Таблица аргументов CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию | Назначение |
|---|---|---|---|---|---|
| `--input` | `-i` | str | да | — | путь к входному файлу |
| `--output` | `-o` | str | нет | `data/output.txt` | путь к выходному файлу |
| `--mode` | `-m` | process / analyze / stats | нет | `process` | режим работы |
| `--verbose` | `-v` | флаг | нет | False | подробный вывод (включает `@log_calls`) |
| `--to-fahrenheit` | — | флаг | нет | False | конвертация температур C → F |
| `--min-mm` | — | float | нет | None | оставить значения >= порога (осадки) |
| `--pressure-reference` | — | float | нет | None | нормализовать давление относительно эталона |

## 9. Как запустить тесты
```bash
PYTHONPATH=src python -m unittest discover tests -v
```

## 10. Автор, группа
- Дмитрук Валентина
- Группа: ИТ-1
- Репозиторий: https://github.com/Al1v33/weather-cli