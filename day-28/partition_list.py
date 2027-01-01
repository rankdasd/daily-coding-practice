"""Day 28：分隔链表

给定一个值 x，把链表分隔成两部分：所有小于 x 的节点排在
前面，所有大于或等于 x 的节点排在后面，两部分内部都保持
原来的相对顺序。比如 1->4->3->2->5->2 按 x=3 分隔，
变成 1->2->2->4->3->5。
Day 26 是按位置把一条链表拆成奇偶两条再接起来，Day 28
是按值的大小拆成两条再接起来，招数一样，拆分的标准不同。
只改指针，不换值。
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


def partition(head: "Node | None", x: int) -> "Node | None":
    """小于 x 的节点排前面，其余排后面，各自保持原顺序。"""
    # 两个假头节点分别串起「小于 x」和「大于或等于 x」两条链
    small_dummy = Node(0)
    large_dummy = Node(0)
    small_tail = small_dummy
    large_tail = large_dummy
    node = head
    while node is not None:
        nxt = node.next  # 先记好下一个，免得接过去就找不到
        node.next = None
        if node.value < x:
            small_tail.next = node
            small_tail = node
        else:
            large_tail.next = node
            large_tail = node
        node = nxt
    # 把大链整段接在小链尾巴上
    small_tail.next = large_dummy.next
    return small_dummy.next


def main() -> None:
    print(to_list(partition(from_list([1, 4, 3, 2, 5, 2]), 3)))
    print(to_list(partition(from_list([2, 1]), 2)))
    print(to_list(partition(from_list([]), 0)))


if __name__ == "__main__":
    # 自测
    assert to_list(partition(from_list([1, 4, 3, 2, 5, 2]), 3)) == [1, 2, 2, 4, 3, 5]
    assert to_list(partition(from_list([2, 1]), 2)) == [1, 2]
    assert to_list(partition(from_list([]), 0)) == []
    assert to_list(partition(from_list([1, 2, 3]), 5)) == [1, 2, 3]
    assert to_list(partition(from_list([3, 2, 1]), 0)) == [3, 2, 1]
    main()
