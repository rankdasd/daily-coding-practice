"""Day 25：两两交换链表中的节点

把链表里相邻的两个节点交换位置：1->2->3->4 变成 2->1->4->3，
节点数是奇数时最后一个留在原地。Day 24 是跳过重复节点，
Day 25 是改指针的指向顺序：用一个假头节点站在最前面，
每次处理它后面的两个节点，先记好第三个节点，再把这一对
掉个头接回去，然后往后挪两个位置继续。只改指针，不换值。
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


def swap_pairs(head: "Node | None") -> "Node | None":
    """两两交换相邻节点，只改指针，不换节点里的值。"""
    # dummy 是个假头节点，让第一对和后面的每一对处理方式一样
    dummy = Node(0, head)
    prev = dummy
    while prev.next is not None and prev.next.next is not None:
        first = prev.next
        second = first.next
        # 先把这一对后面的部分记好，再掉头，顺序不能乱
        first.next = second.next
        second.next = first
        prev.next = second
        # 这一对处理完了，站到这一对的末尾，继续下一对
        prev = first
    return dummy.next


def main() -> None:
    print(to_list(swap_pairs(from_list([1, 2, 3, 4]))))
    print(to_list(swap_pairs(from_list([1, 2, 3]))))
    print(to_list(swap_pairs(from_list([]))))


if __name__ == "__main__":
    # 自测
    assert to_list(swap_pairs(from_list([1, 2, 3, 4]))) == [2, 1, 4, 3]
    assert to_list(swap_pairs(from_list([1, 2, 3]))) == [2, 1, 3]
    assert to_list(swap_pairs(from_list([]))) == []
    assert to_list(swap_pairs(from_list([1]))) == [1]
    assert to_list(swap_pairs(from_list([1, 2]))) == [2, 1]
    main()
