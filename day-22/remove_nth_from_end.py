"""Day 22：删除链表的倒数第 N 个节点

Day 20、Day 21 用快慢指针的速度差，Day 22 用两个指针的距离差：
先让 fast 先走 n 步，再让 slow 和 fast 一起走。fast 走到尾时，
slow 正好停在要删节点的前一个位置，改一下指向就删掉了，
不用先数一遍链表有多长。加一个哑节点在头前面，
删头节点时也不用单独处理。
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


def remove_nth_from_end(head: "Node | None", n: int) -> "Node | None":
    """删除倒数第 n 个节点（n 从 1 开始数），返回新的头节点。"""
    dummy = Node(0, head)
    slow = dummy
    fast = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next is not None:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next
    return dummy.next


def main() -> None:
    print(to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 2)))
    print(to_list(remove_nth_from_end(from_list([1, 2]), 2)))
    print(to_list(remove_nth_from_end(from_list([1]), 1)))


if __name__ == "__main__":
    # 自测
    assert to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 1)) == [1, 2, 3, 4]
    assert to_list(remove_nth_from_end(from_list([1, 2, 3, 4, 5]), 5)) == [2, 3, 4, 5]
    assert to_list(remove_nth_from_end(from_list([1, 2]), 2)) == [2]
    assert to_list(remove_nth_from_end(from_list([1]), 1)) == []
    main()
