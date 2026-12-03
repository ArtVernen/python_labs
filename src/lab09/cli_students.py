import argparse
import sys

from src.lab08.models import format_student
from src.lab09.group import (
    add_student,
    list_students,
    find_students,
    remove_student,
    update_student,
)


def main():
    parser = argparse.ArgumentParser(
        description="База данных студентов"
    )

    parser.add_argument(
        "--db",
        default="data/lab09/students.csv"
    )

    commands = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Добавление студента
    add = commands.add_parser("add")
    add.add_argument("--fio", required=True)
    add.add_argument("--birthdate", required=True)
    add.add_argument("--group", required=True)
    add.add_argument("--gpa", required=True)

    # Вывод списка
    show = commands.add_parser("list")
    show.add_argument("--sort", choices=["fio", "gpa"])

    # Поиск студента
    find = commands.add_parser("find")
    find.add_argument("--q", required=True)

    # Удаление студента
    remove = commands.add_parser("remove")
    remove.add_argument("--fio", required=True)

    # Обновление данных
    update = commands.add_parser("update")
    update.add_argument("--fio", required=True)
    update.add_argument("--gpa")
    update.add_argument("--group")
    update.add_argument("--birthdate")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": float(args.gpa),
            }

            add_student(args.db, student)
            print("Студент добавлен")

        elif args.command == "list":
            students = list_students(args.db, args.sort)

            if not students:
                print("Список студентов пуст")

            for student in students:
                print(format_student(student))

        elif args.command == "find":
            students = find_students(args.db, args.q)

            if not students:
                print("Студенты не найдены")

            for student in students:
                print(format_student(student))

        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print("Удалено записей:", count)

        elif args.command == "update":
            fields = {}

            if args.gpa is not None:
                fields["gpa"] = float(args.gpa)

            if args.group is not None:
                fields["group"] = args.group

            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate

            if not fields:
                raise ValueError(
                    "Укажите хотя бы одно поле для обновления"
                )

            if update_student(args.db, args.fio, **fields):
                print("Данные обновлены")
            else:
                raise ValueError("Студент не найден")

    except (ValueError, KeyError, OSError) as error:
        print("Ошибка:", error, file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())