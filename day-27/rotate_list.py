"""Day 27：旋转链表

把链表向右旋转 k 个位置：尾部的 k 个节点整段搬到前面，
比如 1->2->3->4->5 向右旋转 2 位变成 4->5->1->2->3。
Day 26 是把一条链表拆成两条再接起来，Day 27 是先把
尾巴接回头、临时围成一个环，再在新的断开处剪开。
只改指针，不换值。k 比链表还长时先对长度取余，
转满一圈等于没转。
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


def to_list(head: "Node | None") -> list[int]:
    """把链表拆回普通列表，方便看结果。"""
    values: list[int] = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def rotate_right(head: "Node | None", k: int) -> "Node | None":
    """向右旋转 k 个位置：最后 k 个节点整段搬到前面。"""
    if head is None or head.next is None or k == 0:
        return head
    # 先数长度并找到尾节点
    length = 1
    tail = head
    while tail.next is not None:
        tail = tail.next
        length += 1
    k %= length
    if k == 0:
        return head
    # 尾巴接回头，围成一个环
    tail.next = head
    # 新的头在从头走 length - k 步的位置，
    # 它前一个节点就是新的尾巴，剪开即可
    new_tail = head
    for _ in range(length - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    return new_head


def main() -> None:
    print(to_list(rotate_right(from_list([1, 2, 3, 4, 5]), 2)))
    print(to_list(rotate_right(from_list([0, 1, 2]), 4)))
    print(to_list(rotate_right(from_list([1]), 0)))


if __name__ == "__main__":
    # 自测
    assert to_list(rotate_right(from_list([1, 2, 3, 4, 5]), 2)) == [4, 5, 1, 2, 3]
    assert to_list(rotate_right(from_list([0, 1, 2]), 4)) == [2, 0, 1]
    assert to_list(rotate_right(from_list([1]), 0)) == [1]
    assert to_list(rotate_right(from_list([]), 3)) == []
    assert to_list(rotate_right(from_list([1, 2]), 2)) == [1, 2]
    main()
