"""Day 24：删除有序链表中的重复元素

链表已经从小到大排好，相同的数会挨在一起。Day 22 删的是倒数第 N 个
节点，Day 24 删的是重复的节点：从头往后走，当前节点和下一个节点
值一样时，就把 next 跳过下一个，重复的那个自然被摘掉；不一样才
往前走一步。一遍走完，每个数只剩一个。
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


def remove_duplicates(head: "Node | None") -> "Node | None":
    """删掉有序链表里的重复节点，每个值只留第一个。"""
    node = head
    while node is not None and node.next is not None:
        if node.value == node.next.value:
            # 下一个是重复的：跳过它，自己先不动，防连着三个相同
            node.next = node.next.next
        else:
            node = node.next
    return head


def main() -> None:
    print(to_list(remove_duplicates(from_list([1, 1, 2]))))
    print(to_list(remove_duplicates(from_list([1, 1, 2, 3, 3]))))
    print(to_list(remove_duplicates(from_list([1, 2, 3]))))


if __name__ == "__main__":
    # 自测
    assert to_list(remove_duplicates(from_list([1, 1, 2]))) == [1, 2]
    assert to_list(remove_duplicates(from_list([1, 1, 2, 3, 3]))) == [1, 2, 3]
    assert to_list(remove_duplicates(from_list([1, 2, 3]))) == [1, 2, 3]
    assert to_list(remove_duplicates(from_list([1, 1, 1]))) == [1]
    assert to_list(remove_duplicates(from_list([]))) == []
    main()
