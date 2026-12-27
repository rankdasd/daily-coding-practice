"""Day 23：判断链表是不是回文

把前几天的招数组合起来：先用 Day 21 的快慢指针找到中间节点，
再用 Day 18 的方法把后半段链表反转，然后从头和从尾一起往中间走，
逐个比较。全部对得上，就是回文。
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


def reverse(head: "Node | None") -> "Node | None":
    """反转链表（Day 18 的做法），返回新的头节点。"""
    prev: "Node | None" = None
    node = head
    while node is not None:
        nxt = node.next
        node.next = prev
        prev = node
        node = nxt
    return prev


def is_palindrome(head: "Node | None") -> bool:
    """判断链表从前往后读和从后往前读是否一样。"""
    if head is None or head.next is None:
        return True
    # 快慢指针找中间：slow 停在后半段的第一个节点
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    # 反转后半段，再从两头往中间逐个比较
    back = reverse(slow)
    front = head
    while back is not None:
        if front.value != back.value:
            return False
        front = front.next
        back = back.next
    return True


def main() -> None:
    print(is_palindrome(from_list([1, 2, 2, 1])))
    print(is_palindrome(from_list([1, 2, 3, 2, 1])))
    print(is_palindrome(from_list([1, 2])))


if __name__ == "__main__":
    # 自测
    assert is_palindrome(from_list([1, 2, 2, 1])) is True
    assert is_palindrome(from_list([1, 2, 3, 2, 1])) is True
    assert is_palindrome(from_list([1, 2])) is False
    assert is_palindrome(from_list([1])) is True
    assert is_palindrome(from_list([])) is True
    main()
