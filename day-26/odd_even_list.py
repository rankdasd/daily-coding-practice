"""Day 26：奇偶链表

把链表按位置重新排：奇数位置的节点排在前面，偶数位置的
排在后面，各自保持原来的相对顺序。比如 1->2->3->4->5
变成 1->3->5->2->4。Day 25 是相邻两个节点掉头，
Day 26 是把一条链表拆成两条再接起来：两个指针分别串
奇数位和偶数位的节点，走完一遍后把偶数位那条接在
奇数位那条的尾巴上。只改指针，不换值。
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


def odd_even_list(head: "Node | None") -> "Node | None":
    """奇数位置的节点排前面，偶数位置的排后面，相对顺序不变。"""
    if head is None:
        return None
    odd = head
    even = head.next
    even_head = even
    while even is not None and even.next is not None:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    # 偶数位那条整段接在奇数位那条的尾巴上
    odd.next = even_head
    return head


def main() -> None:
    print(to_list(odd_even_list(from_list([1, 2, 3, 4, 5]))))
    print(to_list(odd_even_list(from_list([2, 1, 3, 5, 6, 4, 7]))))
    print(to_list(odd_even_list(from_list([]))))


if __name__ == "__main__":
    # 自测
    assert to_list(odd_even_list(from_list([1, 2, 3, 4, 5]))) == [1, 3, 5, 2, 4]
    assert to_list(odd_even_list(from_list([2, 1, 3, 5, 6, 4, 7]))) == [2, 3, 6, 7, 1, 5, 4]
    assert to_list(odd_even_list(from_list([]))) == []
    assert to_list(odd_even_list(from_list([1]))) == [1]
    assert to_list(odd_even_list(from_list([1, 2]))) == [1, 2]
    main()
