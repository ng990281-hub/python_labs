
from typing import Any, Iterable


class Node:
    """Узел односвязного списка."""

    def __init__(self, value: Any, next=None):
        """Создаёт узел со значением и ссылкой на следующий узел."""
        self.value = value
        self.next = next


def ll_from_list(values: Iterable) -> Node | None:
    """Создаёт односвязный список из переданной последовательности значений."""
    head = None
    for value in reversed(list(values)):
        head = Node(value, head)
    return head


def ll_to_list(head: Node | None) -> list:
    """Преобразует односвязный список в обычный список Python."""
    result = []
    cur = head
    while cur is not None:
        result.append(cur.value)
        cur = cur.next
    return result


def ll_length(head: Node | None) -> int:
    """Подсчитывает количество узлов в односвязном списке."""
    cnt = 0
    cur = head
    while cur is not None:
        cnt += 1
        cur = cur.next
    return cnt


def ll_prepend(head: Node | None, value: Any) -> Node:
    """Добавляет новый узел в начало списка и возвращает его."""
    return Node(value, head)


def ll_append(head: Node | None, value: Any) -> Node:
    """Добавляет новый узел в конец списка и возвращает первый узел."""
    new_node = Node(value)

    if head is None:
        return new_node

    cur = head
    while cur.next is not None:
        cur = cur.next

    cur.next = new_node
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    """Вставляет новый узел по указанному индексу."""
    if idx < 0 or idx > ll_length(head):
        raise IndexError(f"Индекс {idx} вне диапазона")

    if idx == 0:
        return Node(value, head)

    cur = head
    for _ in range(idx - 1):
        cur = cur.next

    cur.next = Node(value, cur.next)
    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    """Удаляет первый узел с указанным значением и возвращает изменённый список."""
    if head is None:
        raise ValueError("Значение не найдено")

    if head.value == value:
        return head.next

    current = head
    while current.next is not None and current.next.value != value:
        current = current.next

    if current.next is None:
        raise ValueError("Значение не найдено")

    current.next = current.next.next
    return head


def ll_reverse(head: Node | None) -> Node | None:
    """Разворачивает односвязный список в обратном порядке."""
    prev = None
    cur = head

    while cur is not None:
        nxt = cur.next  # Сохраняем следующий узел.
        cur.next = prev  # Меняем направление ссылки.
        prev = cur
        cur = nxt

    return prev


def ll_repr(head: Node | None) -> str:
    """Возвращает строковое представление списка со стрелками между узлами."""
    parts = []
    cur = head

    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next

    parts.append("None")
    return " -> ".join(parts)


def ll_middle(head: Node | None) -> Node | None:
    """Находит средний узел списка с помощью двух указателей."""
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

    return slow


def ll_has_cycle(head: Node | None) -> bool:
    """Проверяет наличие цикла в списке с помощью двух указателей."""
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False


if __name__ == "__main__":

    head = ll_from_list([4, 5, 6])
    print("from list:", ll_repr(head))

    print("to list:", ll_to_list(head))

    print("length:", ll_length(head))

    head = ll_prepend(head, 0)
    print("prepend 0:", ll_repr(head))

    head = ll_append(head, 4)
    print("append 4:", ll_repr(head))

    head = ll_insert(head, 2, 99)
    print("insert(2, 99):", ll_repr(head))

    head = ll_remove(head, 99)
    print("remove(99):", ll_repr(head))

    head = ll_reverse(head)
    print("reverse:", ll_repr(head))

    try:
        ll_insert(head, 100, 5)
    except IndexError as e:
        print("insert вне диапазона:", e)

    try:
        ll_remove(head, 1000)
    except ValueError as e:
        print("remove отсутствующего:", e)

    mid = ll_middle(head)
    print("Средний элемент:", mid.value if mid else None)

    print("Есть ли цикл:", ll_has_cycle(head))
