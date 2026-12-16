import csv
import unittest
from pathlib import Path

from reports import export_csv
from storage import load_students, save_students

STUDENTS = [{"student_id": "S1", "name": "Олена Їжак", "group": "КН-11", "scores": [70, 70]}]


class StorageTests(unittest.TestCase):
    def test_save_and_load(self):
        path = Path("data") / "test_students.json"
        save_students(STUDENTS, path)
        self.assertEqual(load_students(path), STUDENTS)

    def test_broken_json(self):
        path = Path("data") / "test_broken.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            file.write("{broken")
        with self.assertRaises(ValueError):
            load_students(path)
        self.assertEqual(path.read_text(encoding="utf-8"), "{broken")

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            load_students(Path("data") / "no_such_file.json")

    def test_csv(self):
        path = Path("data") / "test_report.csv"
        export_csv(STUDENTS, path)
        with path.open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
        self.assertEqual(rows[0]["ім'я"], "Олена Їжак")
        self.assertEqual(rows[0]["допуск"], "допущено")


if __name__ == "__main__":
    unittest.main()