import timeit
from collections import deque

from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend

SIZES = (10_000, 100_000)
OUT_CSV = "data/lab10/bench.csv"
HEADER = ("operation", "n", "list_seconds", "deque_or_ll_seconds", "ratio")


def bench_queue(n: int) -> tuple[float, float]:
    """n раз list.pop(0) против n раз deque.popleft(). Структуры готовим до замера."""
    lst = list(range(n))
    dq = deque(range(n))
    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """n раз list.insert(0, x) против n раз head = ll_prepend(head, x)."""
    lst = []
    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    head = None

    def step():
        nonlocal head
        head = ll_prepend(head, 1)  # голова меняется на каждом шаге

    t_ll = timeit.timeit(step, number=n)
    return t_list, t_ll


def print_table(rows: list[tuple]) -> None:
    """Печатает таблицу: операция, n, list, deque/ll, во сколько раз."""
    print(f"{'операция':<16}{'n':>9}{'list, с':>12}{'deque/ll, с':>14}{'во сколько раз':>16}")
    print("-" * 67)
    for operation, n, t_list, t_other, ratio in rows:
        print(f"{operation:<16}{n:>9}{t_list:>12}{t_other:>14}{ratio:>15}x")


def main() -> None:
    """Запускает бенчмарки, печатает таблицу и сохраняет её в CSV."""
    rows = []
    for n in SIZES:
        for name, func in (("queue_pop", bench_queue), ("insert_front", bench_prepend)):
            t_list, t_other = func(n)
            rows.append((name, n, f"{t_list:.6f}", f"{t_other:.6f}", f"{t_list / t_other:.1f}"))

    print_table(rows)
    write_csv(rows, OUT_CSV, header=HEADER)
    print("\nСохранено:", OUT_CSV)


if __name__ == "__main__":
    main()
