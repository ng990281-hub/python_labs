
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
