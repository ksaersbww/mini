from rules import validate_score


class DuplicateStudentError(ValueError):
    """Студент із таким ID вже є у журналі."""


class Student:
    def __init__(self, student_id, name, group):
        student_id, name, group = student_id.strip(), name.strip(), group.strip()
        if not student_id or not name or not group:
            raise ValueError("ID студента, ім'я та група не можуть бути порожніми.")
        self.student_id = student_id
        self.name = name
        self.group = group
        self.scores = []

    def add_score(self, score):
        validate_score(score)
        self.scores.append(score)

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "group": self.group,
            "scores": list(self.scores),
        }

    def __repr__(self):
        return f"Student({self.student_id!r}, {self.name!r}, {self.group!r}, {self.scores!r})"


class Journal:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        if self.find_by_id(student.student_id) is not None:
            raise DuplicateStudentError(f"Студент із ID '{student.student_id}' вже є.")
        self.students.append(student)

    def find_by_id(self, student_id):
        student_id = student_id.strip().lower()
        for student in self.students:
            if student.student_id.lower() == student_id:
                return student
        return None

    def to_list(self):
        return [student.to_dict() for student in self.students]


def student_from_dict(data):
    if not isinstance(data, dict):
        raise ValueError("запис студента має бути JSON-об'єктом.")
    for key in ("student_id", "name", "group", "scores"):
        if key not in data:
            raise ValueError(f"відсутнє поле '{key}' у записі студента.")
    for key in ("student_id", "name", "group"):
        if not isinstance(data[key], str):
            raise ValueError(f"поле '{key}' має бути рядком.")
    if not isinstance(data["scores"], list):
        raise ValueError("поле 'scores' має бути списком.")
    student = Student(data["student_id"], data["name"], data["group"])
    for score in data["scores"]:
        try:
            student.add_score(score)
        except TypeError as error:
            raise ValueError(str(error))
    return student


def journal_from_list(items):
    if not isinstance(items, list):
        raise ValueError("файл має містити JSON-список студентів.")
    journal = Journal()
    for item in items:
        journal.add_student(student_from_dict(item))
    return journal