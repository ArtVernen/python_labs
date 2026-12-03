import csv
from pathlib import Path
from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    validate_student,
)

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    path = Path(path)

    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=HEADER)
            writer.writeheader()


def load_students(path):
    ensure_storage(path)
    students = []

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != list(HEADER):
            raise ValueError("Некорректный заголовок CSV")

        for row in reader:
            if None in row or None in row.values():
                raise ValueError("Некорректное количество полей")

            row["gpa"] = float(row["gpa"])
            student = student_from_dict(row)
            students.append(student)

    return students


def save_students(path, students):
    ensure_storage(path)

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student):
    validate_student(student)

    students = load_students(path)
    students.append(student)

    save_students(path, students)


def list_students(path, sort_by=None):
    students = load_students(path)

    if sort_by is None:
        return students

    elif sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"])

    elif sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])

    else:
        raise ValueError("Неизвестный способ сортировки")


def find_students(path, substr):
    students = load_students(path)
    result = []

    for student in students:
        if substr.lower() in student["fio"].lower():
            result.append(student)

    return result


def remove_student(path, fio):
    students = load_students(path)
    result = []
    count = 0

    for student in students:
        if student["fio"] == fio:
            count += 1
        else:
            result.append(student)

    save_students(path, result)

    return count


def update_student(path, fio, **fields):
    for key in fields:
        if key not in HEADER:
            raise KeyError(key)

    students = load_students(path)

    for student in students:
        if student["fio"] == fio:
            student.update(fields)
            validate_student(student)

            save_students(path, students)

            return True

    return False