"""Day 15：用两个栈实现队列

队列是先进先出：先放进去的元素先出来。只用栈（后进先出）也能
搭出队列：一个栈专门负责入队，另一个栈专门负责出队。出队时如
果出队栈是空的，就把入队栈里的元素一次性倒进出队栈——倒一次顺
序就翻过来了，正好变成先进先出；出队栈不空时直接从它顶上取，
不用再倒。
"""


class QueueWithTwoStacks:
    """只用两个栈实现的队列：入队 O(1)，出队均摊 O(1)。"""

    def __init__(self) -> None:
        self._in_stack: list[int] = []
        self._out_stack: list[int] = []

    def enqueue(self, value: int) -> None:
        """入队：放进负责入队的栈。"""
        self._in_stack.append(value)

    def dequeue(self) -> int:
        """出队：返回最早入队的元素；空队列会报 IndexError。"""
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())
        if not self._out_stack:
            raise IndexError("dequeue from empty queue")
        return self._out_stack.pop()

    def peek(self) -> int:
        """看一眼队首元素，不把它取出来；空队列会报 IndexError。"""
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())
        if not self._out_stack:
            raise IndexError("peek from empty queue")
        return self._out_stack[-1]

    def is_empty(self) -> bool:
        """队列是否为空。"""
        return not self._in_stack and not self._out_stack

    def size(self) -> int:
        """队列里现在有几个元素。"""
        return len(self._in_stack) + len(self._out_stack)


def main() -> None:
    queue = QueueWithTwoStacks()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    print(queue.dequeue())
    queue.enqueue(4)
    print(queue.dequeue())
    print(queue.dequeue())
    print(queue.dequeue())


if __name__ == "__main__":
    # 自测
    q = QueueWithTwoStacks()
    assert q.is_empty() is True
    assert q.size() == 0
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert q.peek() == 1
    assert q.size() == 3
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    q.enqueue(4)
    assert q.dequeue() == 3
    assert q.dequeue() == 4
    assert q.is_empty() is True
    try:
        q.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("空队列出队应该报 IndexError")
    main()
