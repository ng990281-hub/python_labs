from typing import Any, Iterable
class DoublyNode:
    """Узел двусвязного списка (только конструктор)."""
    def __init__(self, value: Any, prev: "DoublyNode | None" = None, next: "DoublyNode | None" = None):
        self.value = value
        self.prev = prev
        self.next = next


def dll_from_list(values: Iterable[Any]) -> DoublyNode | None:
    """Собрать двусвязный список из обычного списка."""
    head = None
    tail = None
    for val in values:
        new_node = DoublyNode(val, prev=tail)
        if head is None:
            head = new_node
            tail = new_node
        else:
            tail.next = new_node
            tail = new_node
    return head


def dll_append(head: DoublyNode | None, value: Any) -> DoublyNode:
    """Добавить элемент в конец двусвязного списка."""
    if head is None:
        return DoublyNode(value)
    cur = head
    while cur.next is not None:
        cur = cur.next
    cur.next = DoublyNode(value, prev=cur)
    return head


def dll_repr(head: DoublyNode | None) -> str:
    """Строковое представление двусвязного списка."""
    if head is None:
        return "None"
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    return "None <- " + " <-> ".join(parts) + " -> None"


if __name__ == "__main__":
    head = dll_from_list(["A", "B", "C"])
    print("from list ['A', 'B', 'C']:", dll_repr(head))

    head = dll_append(head, "E")
    print("append E:", dll_repr(head))

    print("repr:", dll_repr(head))












