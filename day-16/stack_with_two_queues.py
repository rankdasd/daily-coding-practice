"""Day 16：用两个队列实现栈

栈是后进先出：最后放进去的元素先出来。只用队列（先进先出）也
能搭出栈：准备两个队列，始终让其中一个是空的。入栈时把新元素
放进有元素的那个队列；出栈时把那个队列里的元素一个个挪到空队
列，只留最后一个——它就是最后入栈的，取出来正好是后进先出，
挪完之后两个队列的角色就互换了。
"""


from collections import deque


class StackWithTwoQueues:
    """只用两个队列实现的栈：入栈 O(1)，出栈 O(n)。"""

    def __init__(self) -> None:
        self._q1: deque[int] = deque()
        self._q2: deque[int] = deque()

    def _active(self) -> deque[int]:
        """返回现在装着元素的队列；两个都空时返回 q1。"""
        return self._q1 if self._q1 else self._q2

    def _other(self, active: deque[int]) -> deque[int]:
        """返回另一个（空的）队列。"""
        return self._q2 if active is self._q1 else self._q1

    def push(self, value: int) -> None:
        """入栈：放进现在装着元素的那个队列。"""
        self._active().append(value)

    def pop(self) -> int:
        """出栈：返回最后入栈的元素；空栈会报 IndexError。"""
        active = self._active()
        if not active:
            raise IndexError("pop from empty stack")
        other = self._other(active)
        while len(active) > 1:
            other.append(active.popleft())
        return active.popleft()

    def peek(self) -> int:
        """看一眼栈顶元素，不把它取出来；空栈会报 IndexError。"""
        value = self.pop()
        self.push(value)
        return value

    def is_empty(self) -> bool:
        """栈是否为空。"""
        return not self._q1 and not self._q2

    def size(self) -> int:
        """栈里现在有几个元素。"""
        return len(self._q1) + len(self._q2)


def main() -> None:
    stack = StackWithTwoQueues()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(stack.pop())
    stack.push(4)
    print(stack.pop())
    print(stack.pop())
    print(stack.pop())


if __name__ == "__main__":
    # 自测
    s = StackWithTwoQueues()
    assert s.is_empty() is True
    assert s.size() == 0
    s.push(1)
    s.push(2)
    s.push(3)
    assert s.peek() == 3
    assert s.size() == 3
    assert s.pop() == 3
    assert s.pop() == 2
    s.push(4)
    assert s.pop() == 4
    assert s.pop() == 1
    assert s.is_empty() is True
    try:
        s.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("空栈出栈应该报 IndexError")
    main()
