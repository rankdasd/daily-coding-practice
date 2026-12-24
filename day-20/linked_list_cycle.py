"""Day 20：判断链表有没有环

链表里如果某个节点的 next 指回了前面的节点，就会形成一个环，
顺着走永远走不到尾。用快慢两个指针：慢指针一次走一步，
快指针一次走两步。没有环时快指针先走到尾；有环时快指针
会在环里追上慢指针，两个指针相遇就说明有环。
"""


class Node:
    """链表节点：一个值，加一个指向下一个节点的指针。"""

    def __init__(self, value: int, next: "Node | None" = None) -> None:
        self.value = value
        self.next = next


def from_list(values: list[int]) -> "Node | None":
    """用一个普通列表搭出链表。"""
    head: "Node | None" = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def has_cycle(head: "Node | None") -> bool:
    """用快慢指针判断链表是否有环。"""
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def main() -> None:
    print(has_cycle(from_list([1, 2, 3, 4])))

    cyclic = from_list([1, 2, 3, 4])
    tail = cyclic
    while tail.next is not None:
        tail = tail.next
    tail.next = cyclic.next  # 尾节点指回第二个节点，形成环
    print(has_cycle(cyclic))

    print(has_cycle(from_list([])))


if __name__ == "__main__":
    # 自测
    assert has_cycle(from_list([1, 2, 3, 4])) is False
    assert has_cycle(from_list([1])) is False
    assert has_cycle(from_list([])) is False
    assert has_cycle(None) is False

    cyclic = from_list([1, 2, 3, 4])
    tail = cyclic
    while tail.next is not None:
        tail = tail.next
    tail.next = cyclic.next
    assert has_cycle(cyclic) is True

    single = Node(1)
    single.next = single
    assert has_cycle(single) is True

    main()
