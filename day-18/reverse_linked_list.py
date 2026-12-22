"""Day 18：反转链表

链表里的每个节点只知道下一个节点是谁，没有下标、不能直接跳到中间。
反转就是把每个节点的“下一个”指回前一个：从头走到尾，一边走一边
把箭头掉头，最后原来的尾节点变成新的头节点。只需要三个变量记住
前一个、当前和下一个节点，走一遍就够了。
"""


class Node:
    """链表节点：一个值，加一个指向下一个节点的指针。"""

    def __init__(self, value: int, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next


def to_list(head: "Node | None") -> list[int]:
    """把链表从头走到尾，收成一个普通列表，方便看结果。"""
    values: list[int] = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def from_list(values: list[int]) -> "Node | None":
    """用一个普通列表搭出链表。"""
    head: "Node | None" = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def reverse_linked_list(head: "Node | None") -> "Node | None":
    """反转链表，返回新的头节点；原链表的节点被就地改了指向。"""
    prev: "Node | None" = None
    current = head
    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    return prev


def main() -> None:
    print(to_list(reverse_linked_list(from_list([1, 2, 3, 4, 5]))))
    print(to_list(reverse_linked_list(from_list([1]))))
    print(to_list(reverse_linked_list(from_list([]))))


if __name__ == "__main__":
    # 自测
    assert to_list(reverse_linked_list(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_linked_list(from_list([1, 2]))) == [2, 1]
    assert to_list(reverse_linked_list(from_list([1]))) == [1]
    assert to_list(reverse_linked_list(from_list([]))) == []
    assert to_list(reverse_linked_list(None)) == []
    main()
