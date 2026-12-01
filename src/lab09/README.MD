# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI
## Задание А
### group.py
``` python

import csv
from pathlib import Path

from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    student_to_dict,
    validate_student
)


HEADER = STUDENT_FIELDS


def ensure_storage(path):
    """Создает CSV-файл с заголовком, если он еще не существует."""
    path = Path(path)

    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)

        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS)
            writer.writeheader()


def load_students(path):
    """Загружает студентов из CSV-файла и проверяет корректность данных."""
    ensure_storage(path)

    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            raise ValueError("В файле нет строки-заголовка")

        if set(reader.fieldnames) != set(HEADER):
            raise ValueError("Неверный заголовок")

        students = []

        for n, r in enumerate(reader, start=2):
            if None in r:
                raise ValueError("Лишние колонки в строке")

            try:
                students.append(student_from_dict(r))
            except (ValueError, TypeError, KeyError) as e:
                raise ValueError(f"Ошибка в строке {n}: {e}")

    return students


def save_students(path, students):
    """Проверяет данные студентов и сохраняет их в CSV-файл."""
    for student in students:
        validate_student(student)

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)


def add_student(path, student):
    """Добавляет нового студента, если студент с таким ФИО еще не существует."""
    validate_student(student)

    students = load_students(path)

    for s in students:
        if s["fio"] == student["fio"]:
            raise ValueError("Студент с таким ФИО уже существует")

    students.append(student_to_dict(student))
    save_students(path, students)


def list_students(path, sort_by=None):
    """Возвращает список студентов с возможностью сортировки по ФИО или GPA."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("Неизвестное поле сортировки")

    students = load_students(path)

    if sort_by is None:
        return students

    return sorted(students, key=lambda x: x[sort_by])


def find_students(path, substr):
    """Находит студентов, в ФИО которых содержится заданная подстрока."""
    students = load_students(path)

    substr_l = substr.lower()

    return [s for s in students if substr_l in s["fio"].lower()]


def remove_student(path, fio):
    """Удаляет студента по ФИО и возвращает количество удаленных записей."""
    students = load_students(path)

    new = [s for s in students if s["fio"] != fio]

    removed = len(students) - len(new)

    if removed > 0:
        save_students(path, new)

    return removed


def update_student(path, fio, **fields):
    """Изменяет данные студента по ФИО после проверки новых значений."""
    for k in fields:
        if k not in HEADER:
            raise KeyError(f"Неизвестный ключ: {k}")

    students = load_students(path)

    for i, student in enumerate(students):
        if student["fio"] == fio:
            updated = dict(student)
            updated.update(fields)

            validate_student(updated)

            students[i] = updated

            save_students(path, students)

            return True

    return False


```
1. ensure_storage() - Отвечает за подготовку файла для хранения информации о студентах. Если файл отсутствует, создает его вместе с названиями столбцов.
2. load_students() - Считывает информацию о студентах из файла и преобразует ее в список записей. Также следит за тем, чтобы структура файла и сами данные были правильными.
3. save_students() - Сохраняет список студентов в CSV-файл, предварительно проверяя каждую запись на соответствие требованиям.
4. add_student() - Позволяет добавить нового студента. Не разрешает добавлять двух студентов с одинаковым ФИО.
5. list_students() - Выводит список всех имеющихся студентов. Позволяет упорядочить записи по имени или среднему баллу.
6. find_students() - Позволяет найти нужных студентов, введя только часть их ФИО. При поиске не учитывается разница между заглавными и строчными буквами.
7. remove_student() - Убирает из списка студента с указанным ФИО и обновляет файл. Возвращает число удаленных записей.
8. update_student() - Позволяет обновить информацию о конкретном студенте. Если студент найден и данные прошли проверку, изменения сохраняются.

## Задание В
### cli_students.py
``` python

import argparse
import sys

from src.lab08.models import make_student, format_student
from src.lab09.group import (
    add_student,
    list_students,
    find_students,
    remove_student,
    update_student
)


def main():
    """Обрабатывает команды пользователя и выполняет операции с данными студентов."""
    parser = argparse.ArgumentParser(description="CLI-утилита для управления данными студентов")

    parser.add_argument("--db", default="data/lab09/students.csv", help="Путь к базе данных")

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Добавление студента
    parser_add = subparsers.add_parser("add", help="Добавить студента")
    parser_add.add_argument("--fio", required=True, help="ФИО студента")
    parser_add.add_argument("--birthdate", required=True, help="Дата рождения")
    parser_add.add_argument("--group", required=True, help="Группа студента")
    parser_add.add_argument("--gpa", required=True, type=float, help="Средний балл")

    # Список студентов
    parser_list = subparsers.add_parser("list", help="Вывести список студентов")
    parser_list.add_argument(
        "--sort",
        choices=("fio", "gpa"),
        help="Сортировка студентов"
    )

    # Поиск студента
    parser_find = subparsers.add_parser("find", help="Найти студента по ФИО")
    parser_find.add_argument("--q", required=True, help="Поиск по ФИО")

    # Удаление студента
    parser_remove = subparsers.add_parser("remove", help="Удалить студента")
    parser_remove.add_argument("--fio", required=True, help="ФИО студента")

    # Обновление студента
    parser_update = subparsers.add_parser("update", help="Обновить данные студента")
    parser_update.add_argument("--fio", required=True, help="ФИО студента")
    parser_update.add_argument("--birthdate", default=None, help="Новая дата рождения")
    parser_update.add_argument("--group", default=None, help="Новая группа")
    parser_update.add_argument("--gpa", default=None, type=float, help="Новый GPA")

    args = parser.parse_args()

    try:
        if args.command == "add":
            student = make_student(
                args.fio,
                args.birthdate,
                args.group,
                args.gpa
            )

            add_student(args.db, student)
            print(f"Добавлен: {format_student(student)}")

        elif args.command == "list":
            students = list_students(args.db, args.sort)

            if not students:
                print("Нет студентов")

            for s in students:
                print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)

            if not students:
                print("Не найдено")

            for s in students:
                print(format_student(s))

        elif args.command == "remove":
            removed = remove_student(args.db, args.fio)
            print(f"Удалено студентов: {removed}")

        elif args.command == "update":
            fields = {}

            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate

            if args.group is not None:
                fields["group"] = args.group

            if args.gpa is not None:
                fields["gpa"] = args.gpa

            if not fields:
                raise ValueError("Укажите хотя бы одно поле для обновления")

            if update_student(args.db, args.fio, **fields):
                print("Данные студента обновлены")
            else:
                raise ValueError(f"Студент с ФИО {args.fio} не найден")

    except (ValueError, KeyError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())

```
Модуль реализует интерфейс командной строки (CLI) для управления базой данных студентов. Пользователь может добавлять, просматривать, искать, удалять и изменять записи, передавая необходимые параметры при запуске программы.

## Результаты
1. add_student
![](../../images/lab09/add_group.png)
2. find_student
![](../../images/lab09/find_group.png)
3. list_students
![](../../images/lab09/list_group.png)
4. remove_student
![](../../images/lab09/remove_group.png)
5. sort по fio
![](../../images/lab09/sort_fio.png)
6. sort по gpa
![](../../images/lab09/sort_gpa.png)
7. update_student
![](../../images/lab09/update_group.png)
### Итоговый файл
![](../../images/lab09/finish_csv.png)
