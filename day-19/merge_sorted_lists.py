"""Day 19：合并两个有序链表

两个链表都已经从小到大排好了，要把它们合成一个仍然有序的链表。
不用把节点都拆出来重排：两个头节点比一比，谁小谁先接上去，
小的那个往后挪一位，再跟另一个链表的头比，直到有一边用完，
剩下的整段直接接在后面就行。复用原来的节点，不新建节点。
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


def merge_sorted_lists(
    first: "Node | None", second: "Node | None"
) -> "Node | None":
    """合并两个有序链表，返回合并后的头节点；复用原节点，不新建节点。"""
    dummy = Node(0)
    tail = dummy
    while first is not None and second is not None:
        if first.value <= second.value:
            tail.next = first
            first = first.next
        else:
            tail.next = second
            second = second.next
        tail = tail.next
    tail.next = first if first is not None else second
    return dummy.next


def main() -> None:
    print(to_list(merge_sorted_lists(from_list([1, 3, 5]), from_list([2, 4, 6]))))
    print(to_list(merge_sorted_lists(from_list([1, 2]), from_list([]))))
    print(to_list(merge_sorted_lists(from_list([]), from_list([]))))


if __name__ == "__main__":
    # 自测
    assert to_list(merge_sorted_lists(from_list([1, 3, 5]), from_list([2, 4, 6]))) == [1, 2, 3, 4, 5, 6]
    assert to_list(merge_sorted_lists(from_list([1, 2, 4]), from_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(merge_sorted_lists(from_list([5]), from_list([1, 2, 3]))) == [1, 2, 3, 5]
    assert to_list(merge_sorted_lists(from_list([1, 2]), from_list([]))) == [1, 2]
    assert to_list(merge_sorted_lists(from_list([]), from_list([1, 2]))) == [1, 2]
    assert to_list(merge_sorted_lists(from_list([]), from_list([]))) == []
    assert to_list(merge_sorted_lists(None, None)) == []
    main()
