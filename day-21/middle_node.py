"""Day 21：找链表的中间节点

Day 20 用快慢指针判断链表有没有环，Day 21 把同一招用在
找中间节点上：慢指针一次走一步，快指针一次走两步。
快指针走到尾时，慢指针正好走到一半。节点数为偶数时，
返回两个中间节点中靠后的那个。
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


def middle_node(head: "Node | None") -> "Node | None":
    """用快慢指针找中间节点，偶数个节点时返回靠后的那个。"""
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow


def main() -> None:
    print(middle_node(from_list([1, 2, 3, 4, 5])).value)
    print(middle_node(from_list([1, 2, 3, 4])).value)
    print(middle_node(from_list([1])).value)


if __name__ == "__main__":
    # 自测
    assert middle_node(from_list([1, 2, 3, 4, 5])).value == 3
    assert middle_node(from_list([1, 2, 3, 4])).value == 3
    assert middle_node(from_list([1, 2])).value == 2
    assert middle_node(from_list([1])).value == 1
    assert middle_node(from_list([])) is None
    assert middle_node(None) is None

    main()
