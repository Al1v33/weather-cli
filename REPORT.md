# Отчёт о проверке негативных сценариев

| Сценарий | Команда | Код выхода | Результат |
|---|---|---|---|
| Нет файла | `python main.py -i data/missing.txt` | 1 | сообщение «файл не найден» |
| Путь — папка | `python main.py -i data/` | 1 | сообщение «путь не является файлом» |
| Битый JSON | `python main.py -i data/broken.json` | 3 | сообщение «битый JSON» |
| Нет прав на запись | `python main.py -i data/input.txt -o /root/out.txt` | 2 | сообщение «нет прав на запись» |
| Пустой файл | `python main.py -i data/empty.txt` | 0 | предупреждение + пустой результат |

## Как проверить

```bash
export PYTHONPATH=src

# нет файла -> 1
python main.py -i data/missing.txt; echo $?

# путь — папка -> 1
python main.py -i data/; echo $?

# битый JSON -> 3
echo "{ bad json" > data/broken.json
python main.py -i data/broken.json; echo $?

# пустой файл -> 0 + warning
: > data/empty.txt
python main.py -i data/empty.txt; echo $?

# нет прав на запись -> 2
python main.py -i data/input.txt -o /root/out.txt; echo $?