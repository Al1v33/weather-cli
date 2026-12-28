# Отчёт о проверке негативных сценариев

| Сценарий | Команда | Код выхода | Результат |
|---|---|---|---|
| Нет файла | `py main.py -i data/missing.txt` | 1 | сообщение «файл не найден» |
| Путь — папка | `py main.py -i data/` | 1 | сообщение «путь не является файлом» |
| Битый JSON | `py main.py -i data/broken.json` | 3 | сообщение «битый JSON» |
| Нет прав на запись | `py main.py -i data/input.txt -o C:/Windows/System32/out.txt` | 2 | сообщение «нет прав на запись» |
| Пустой файл | `py main.py -i data/empty.txt` | 0 | предупреждение + пустой результат |

## Как проверить

```powershell
$env:PYTHONPATH = "src"
```

### 1. Нет файла - код 1

```powershell
py main.py -i data/missing.txt
$LASTEXITCODE
```

### 2. Путь - папка - код 1

```powershell
py main.py -i data/
$LASTEXITCODE
```

### 3. Битый JSON - код 3

```powershell
Set-Content -Path data/broken.json -Value "{ bad json"
py main.py -i data/broken.json
$LASTEXITCODE
```

### 4. Пустой файл - код 0 + предупреждение

```powershell
New-Item -Path data/empty.txt -ItemType File -Force
py main.py -i data/empty.txt
$LASTEXITCODE
```

### 5. Нет прав на запись - код 2

```powershell
py main.py -i data/input.txt -o C:/Windows/System32/out.txt
$LASTEXITCODE
```
