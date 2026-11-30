import csv
import json
from pathlib import Path

from .models import student_to_dict, student_from_dict, format_student


def students_to_json(students, path):
    data = [student_to_dict(student) for student in students]

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")


def students_from_json(path):
    with open(path, encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Ожидается список студентов")

    students = []
    errors = []

    for i, record in enumerate(data, 1):
        try:
            students.append(student_from_dict(record))
        except ValueError as error:
            errors.append(f"Запись {i}: {error}")

    if errors:
        print(f"Пропущено записей: {len(errors)}")

        for error in errors:
            print(error)

    return students


def students_from_csv(path):
    students = []

    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for i, row in enumerate(reader, 2):
            try:
                row["gpa"] = float(row["gpa"])
                students.append(student_from_dict(row))
            except (ValueError, KeyError, TypeError) as error:
                raise ValueError(f"Строка CSV {i}: {error}") from None

    return students


if __name__ == "__main__":
    folder = Path(__file__).resolve().parents[2] / "data" / "lab08"

    students = students_from_json(folder / "students_input.json")

    print("Студенты из JSON:")

    for student in students:
        print(format_student(student))

    students_to_json(students, folder / "students_output.json")

    print("Записано студентов:", len(students))
    print(
        "Повторное чтение:",
        students == students_from_json(folder / "students_output.json")
    )

    print("\nПроверка битых записей:")

    good = students_from_json(folder / "students_bad.json")

    print("Корректных записей:", len(good))

    print(
        "\nПрочитано из CSV:",
        len(students_from_csv(folder / "students.csv"))
    )