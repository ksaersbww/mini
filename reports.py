import csv
from pathlib import Path
from rules import average_score, is_admitted

def export_csv(students, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["ID", "ім'я", "група", "середнє", "допуск"])
        writer.writeheader()
        for student in students:
            scores = student["scores"]
            average = ""
            if scores:
                average = round(average_score(scores), 2)
            writer.writerow({
                "ID": student["student_id"],
                "ім'я": student["name"],
                "група": student["group"],
                "середнє": average,
                "допуск": is_admitted(scores),
            })