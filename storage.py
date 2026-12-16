import json
from pathlib import Path

def load_students(path):
    path = Path(path)
    try:
        with path.open(encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError:
        raise ValueError(f"файл {path.name} пошкоджений.")

def save_students(students, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_suffix(".tmp")
    with temp_path.open("w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=2)
    temp_path.replace(path)