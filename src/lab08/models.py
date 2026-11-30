from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio, birthdate, group, gpa):
    """Создает и проверяет запись студента."""
    rec = {
        "fio": fio,
        "birthdate": birthdate,
        "group": group,
        "gpa": gpa
    }

    validate_student(rec)
    rec["fio"] = fio.strip()
    rec["group"] = group.strip()
    rec["gpa"] = float(gpa)

    return rec


def validate_student(rec):
    """Проверяет ключи и значения словаря."""
    if not isinstance(rec, dict):
        raise ValueError("Запись должна быть словарем")

    if set(rec) != set(STUDENT_FIELDS):
        raise ValueError("Неверный набор полей студента")

    for field in ("fio", "group"):
        if not isinstance(rec[field], str) or not rec[field].strip():
            raise ValueError(f"{field}: нужна непустая строка")

    birthdate = rec["birthdate"]

    if not isinstance(birthdate, str):
        raise ValueError("birthdate: нужна строка YYYY-MM-DD")

    try:
        birthday = date.fromisoformat(birthdate)
    except ValueError:
        raise ValueError("birthdate: неверная дата") from None

    if birthday.isoformat() != birthdate:
        raise ValueError("birthdate: нужен формат YYYY-MM-DD")

    if birthday > date.today():
        raise ValueError("birthdate: дата из будущего")

    gpa = rec["gpa"]

    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("gpa: должно быть число")

    if not 0 <= gpa <= 5:
        raise ValueError("gpa: средний балл должен быть от 0 до 5")


def student_age(rec, today=None):
    birthday = date.fromisoformat(rec["birthdate"])

    if today is None:
        today = date.today()

    age = today.year - birthday.year

    if (today.month, today.day) < (birthday.month, birthday.day):
        age -= 1

    return age


def format_student(rec):
    parts = rec["fio"].split()
    name = parts[0]

    if len(parts) > 1:
        name += " " + "".join(
            part[0].upper() + "." for part in parts[1:3]
        )

    age = student_age(rec)

    if 11 <= age % 100 <= 14:
        word = "лет"
    elif age % 10 == 1:
        word = "год"
    elif 2 <= age % 10 <= 4:
        word = "года"
    else:
        word = "лет"

    return f"{name} ({rec['group']}), {age} {word}, GPA {rec['gpa']:.2f}"


def student_to_dict(rec):
    validate_student(rec)
    return rec.copy()


def student_from_dict(d):
    validate_student(d)
    return make_student(
        d["fio"],
        d["birthdate"],
        d["group"],
        d["gpa"]
    )


def update_student(rec, **fields):
    """Возвращает новую запись с измененными полями."""
    validate_student(rec)

    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(key)

    result = rec.copy()
    result.update(fields)

    return student_from_dict(result)


if __name__ == "__main__":
    student = make_student(
        "Соколов Артем Ильич",
        "2007-09-20",
        "БИВТ-26-6-1",
        4
    )

    print("Студент:", format_student(student))
    print("До дня рождения:", student_age(student, date(2026, 9, 19)))
    print("В день рождения:", student_age(student, date(2026, 9, 20)))

    new_student = update_student(student, gpa=4.8)

    print("Старый GPA:", student["gpa"])
    print("Новый GPA:", new_student["gpa"])