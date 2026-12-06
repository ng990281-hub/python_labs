
from collections import deque
from typing import Any


def stack_push(st, item) -> None:
    """Добавляет элемент на вершину стека."""
    st.append(item)


def stack_pop(st) -> Any:
    """Удаляет и возвращает верхний элемент стека."""
    if not st:
        raise IndexError("Нельзя снять элемент: стек пустой")
    return st.pop()


def stack_peek(st) -> Any | None:
    """Возвращает верхний элемент стека без удаления."""
    if not st:
        return None
    return st[-1]


def stack_is_empty(st) -> bool:
    """Проверяет, пустой ли стек."""
    return not st


def queue_enqueue(q, item) -> None:
    """Добавляет элемент в конец очереди."""
    q.append(item)


def queue_dequeue(q) -> Any:
    """Удаляет и возвращает первый элемент очереди."""
    if not q:
        raise IndexError("Нельзя снять элемент: очередь пустая")
    return q.popleft()


def queue_peek(q) -> Any | None:
    """Возвращает первый элемент очереди без удаления."""
    if not q:
        return None
    return q[0]


def queue_is_empty(q) -> bool:
    """Проверяет, пустая ли очередь."""
    return not q


def is_balanced(s: str) -> bool:
    """Проверяет правильность расположения скобок в строке с помощью стека."""
    pairs = {")": "(", "]": "[", "}": "{"}
    st = []

    for x in s:
        if x in '([{':
            stack_push(st, x)

        elif x in pairs:
            if stack_is_empty(st) or pairs[x] != stack_pop(st):
                return False

    return stack_is_empty(st)


if __name__ == "__main__":

    # Проверка стека
    st = []

    stack_push(st, 10)
    stack_push(st, 20)
    stack_push(st, 30)

    print("стек:", st)
    print("peek:", stack_peek(st))
    print("pop:", stack_pop(st))
    print("is_empty:", stack_is_empty(st))

    try:
        stack_pop([])
    except IndexError as e:
        print("pop пустого стека: IndexError:", e)

    # Проверка очереди
    q = deque()

    queue_enqueue(q, "a")
    queue_enqueue(q, "b")
    queue_enqueue(q, "c")

    print("очередь:", list(q))
    print("peek:", queue_peek(q))
    print("dequeue:", queue_dequeue(q), ":", list(q))
    print("is_empty:", queue_is_empty(q))

    try:
        queue_dequeue(deque())
    except IndexError as e:
        print("dequeue пустой очереди: IndexError:", e)

    # Проверка скобочной последовательности
    print("скобочная последовательность")
    print("([]{}):", is_balanced("([]{})"))
    print("([)]:", is_balanced("([)]"))
