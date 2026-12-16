from pathlib import Path

from models import Journal, Student, journal_from_list
from reports import export_csv
from rules import average_score, is_admitted, parse_score, worksheet_score
from storage import load_students, save_students

DATA_PATH = Path("data") / "students.json"
REPORT_PATH = Path("data") / "report.csv"

MENU_OPTIONS = {
    "1": "Додати студента",
    "2": "Додати бал роботи студента",
    "3": "Показати середній бал і статус допуску студента",
    "4": "Зберегти у JSON",
    "5": "Експортувати у CSV",
    "0": "Зберегти та вийти",
}


def load_journal():
    try:
        items = load_students(DATA_PATH)
        journal = journal_from_list(items)
    except FileNotFoundError:
        print(f"Файл '{DATA_PATH}' не знайдено. Створюється новий журнал.")
        return Journal()
    except ValueError as error:
        print(f"Не вдалося прочитати {DATA_PATH}: {error}")
        print("Файл не змінено. Виправте або перейменуйте його й запустіть програму знову.")
        return None
    print(f"Завантажено студентів: {len(journal.students)}")
    return journal


def print_menu():
    print("\nМеню:")
    for key, text in MENU_OPTIONS.items():
        print(f"{key}. {text}")


def add_student(journal):
    student_id = input("ID студента: ").strip()
    name = input("Ім'я студента: ").strip()
    group = input("Група студента: ").strip()
    try:
        student = Student(student_id, name, group)
        journal.add_student(student)
    except ValueError as error:
        print(f"Помилка при додаванні студента: {error}")
    else:
        print(f"Студент '{name}' доданий.")


def add_result(journal):
    student = journal.find_by_id(input("ID студента: ").strip())
    if student is None:
        print("Студента з таким ID не знайдено.")
        return
    try:
        score = parse_score(input("Бал роботи студента (0-100): ").strip())
        student.add_score(score)
    except ValueError as error:
        print(f"Помилка при додаванні балу: {error}")
    else:
        print(f"Бал {score} доданий для студента '{student.name}'.")


def show_student(journal):
    student = journal.find_by_id(input("ID студента: ").strip())
    if student is None:
        print("Студента з таким ID не знайдено.")
        return
    if student.scores:
        avg_score = f"{average_score(student.scores):.2f}"
    else:
        avg_score = "немає балів"
    print(f"{student.name} ({student.group})")
    for score in student.scores:
        print(f"  {score} — {worksheet_score(score)}")
    print(f"Середній бал: {avg_score}, Статус допуску: {is_admitted(student.scores)}")


def save_journal(journal):
    try:
        save_students(journal.to_list(), DATA_PATH)
    except OSError as error:
        print(f"Помилка при збереженні у {DATA_PATH}: {error}")
    else:
        print(f"Журнал збережено у {DATA_PATH}.")


def export_report(journal):
    try:
        export_csv(journal.to_list(), REPORT_PATH)
    except OSError as error:
        print(f"Помилка при експорті у {REPORT_PATH}: {error}")
    else:
        print(f"Звіт експортовано у {REPORT_PATH}.")


def main():
    journal = load_journal()
    if journal is None:
        return
    while True:
        print_menu()
        choice = input("Виберіть опцію: ").strip()
        if choice == "1":
            add_student(journal)
        elif choice == "2":
            add_result(journal)
        elif choice == "3":
            show_student(journal)
        elif choice == "4":
            save_journal(journal)
        elif choice == "5":
            export_report(journal)
        elif choice == "0":
            save_journal(journal)
            print("Вихід з програми.")
            break
        else:
            print("Невірна опція. Спробуйте ще раз.")


if __name__ == "__main__":
    main()